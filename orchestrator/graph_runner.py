"""Lightweight LangGraph runner for AI-Staff-HQ multi-agent workflows."""

from __future__ import annotations

import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, TypedDict

from langgraph.graph import StateGraph

from tools.engine.config import get_config
from tools.engine.core import load_specialist, redact_sensitive_text, write_private_json_atomic
from tools.engine.utils import build_semantic_run_filename
from workflows.constants import CACHE_KEY_SEPARATOR


class GraphState(TypedDict, total=False):
    """State passed between graph nodes."""

    topic: str
    workflow_name: str
    log_title: str
    log_path: str
    inputs: Dict[str, Any]
    analysis: str
    technical_plan: str
    executive_brief: str
    
    # keys for expanded workflows
    strategy: str
    spec: str
    code: str
    qa_report: str
    strategy_plan: str
    final_output: str
    status: str
    error: str
    approval_required: bool
    approved: bool
    
    # keys for dynamic looping
    queue: List[Dict[str, str]]
    results: List[Dict[str, str]]
    
    approvals: List[str]
    steps: List[Dict[str, Any]]
    run_id: str


AgentLoader = Callable[[str, Path, Optional[str], Optional[float], Optional[str]], Any]
ApprovalHandler = Callable[[str, GraphState], bool]
PromptBuilder = Callable[[GraphState], str]


def _default_agent_loader(
    specialist_slug: str,
    staff_dir: Path,
    model_override: Optional[str],
    temperature: Optional[float],
    session_id: Optional[str],
):
    return load_specialist(
        specialist_slug,
        staff_dir,
        model_override=model_override,
        temperature=temperature,
        session_id=session_id,
        session_root=get_config().run_session_dir,
    )


class GraphRunner:
    """Orchestrates langgraph graphs with logging and approvals."""

    def __init__(
        self,
        staff_dir: Path,
        *,
        model_override: Optional[str] = None,
        temperature: Optional[float] = None,
        approval_handler: Optional[ApprovalHandler] = None,
        auto_approve: bool = True,
        log_dir: Optional[Path] = None,
        agent_loader: Optional[AgentLoader] = None,
    ):
        self.staff_dir = staff_dir
        self.model_override = model_override
        self.temperature = temperature
        self.approval_handler = approval_handler
        self.auto_approve = auto_approve
        self.log_dir = log_dir or get_config().runs_dir
        self.agent_loader = agent_loader or _default_agent_loader
        self._agent_cache: Dict[str, Any] = {}

    def get_agent(self, specialist_slug: str, session_id: Optional[str] = None):
        """Memoize specialist agents within a run to reduce initialization overhead."""
        # Use separator to avoid ambiguity with timestamps or colons in slugs
        cache_key = f"{specialist_slug}{CACHE_KEY_SEPARATOR}{session_id}" if session_id else specialist_slug
        
        if cache_key not in self._agent_cache:
            agent = self.agent_loader(
                specialist_slug,
                self.staff_dir,
                self.model_override,
                self.temperature,
                session_id,
            )
            self._agent_cache[cache_key] = agent
        return self._agent_cache[cache_key]

    def record_step(self, state: GraphState, name: str, detail: Dict[str, Any]) -> None:
        """Append a structured log entry to the state."""
        steps = state.setdefault("steps", [])
        steps.append(
            {
                "step": name,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                **detail,
            }
        )

    def require_approval(self, gate_name: str, state: GraphState) -> bool:
        """Check for approval before continuing."""
        if self.approval_handler:
            return bool(self.approval_handler(gate_name, state))
        if self.auto_approve:
            return True

        # Blocking input() only works in an interactive terminal. In a UI/server
        # context (e.g. Streamlit) it would hang the whole app, so fail loudly
        # and tell the caller to wire up an approval_handler or auto_approve.
        if not sys.stdin or not sys.stdin.isatty():
            raise RuntimeError(
                f"Approval required at gate '{gate_name}' but no interactive terminal "
                "is available. Pass auto_approve=True or supply an approval_handler "
                "for non-interactive (UI/server) execution."
            )

        response = input(f"[Approve] {gate_name}? (y/N): ").strip().lower()
        return response in {"y", "yes"}

    def make_agent_node(
        self,
        *,
        specialist_slug: str,
        state_key: str,
        prompt_builder: PromptBuilder,
        step_name: Optional[str] = None,
    ) -> Callable[[GraphState], GraphState]:
        """Create a graph node that queries a specialist and stores the output."""

        def node(state: GraphState) -> GraphState:
            # Use run_id as session_id for unified logging
            run_id = state.get("run_id")
            # Use public method
            agent = self.get_agent(specialist_slug, session_id=run_id)
            
            prompt = prompt_builder(state)
            response = agent.query(prompt)
            updated_state: GraphState = {**state, state_key: response}
            self.record_step(
                updated_state,
                step_name or specialist_slug,
                {
                    "specialist": specialist_slug,
                    "prompt": prompt,
                    "output_key": state_key,
                },
            )
            return updated_state

        return node

    def make_approval_node(self, gate_name: str) -> Callable[[GraphState], GraphState]:
        """Create a graph node that enforces human approval."""

        def node(state: GraphState) -> GraphState:
            approved = self.require_approval(gate_name, state)
            self.record_step(
                state,
                gate_name,
                {"approved": approved},
            )
            if not approved:
                raise RuntimeError(f"Approval denied at gate: {gate_name}")
            approvals = state.setdefault("approvals", [])
            approvals.append(gate_name)
            return state

        return node

    def run_graph(
        self,
        graph: Any,
        initial_state: GraphState,
    ) -> GraphState:
        """Execute a compiled graph and persist structured logs."""
        state = dict(initial_state)
        # Ensure ID format matches tools.engine.state (UTC timestamp + hex UUID path safe)
        if "run_id" not in state:
            timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
            short_uuid = uuid.uuid4().hex[:8]
            state["run_id"] = f"{timestamp}_{short_uuid}"

        result: GraphState = state
        graph_error: Optional[BaseException] = None
        try:
            invoked_result = graph.invoke(state)
            if not isinstance(invoked_result, dict):
                raise TypeError("graph.invoke must return a mapping state")
            result = invoked_result
            existing_status = result.get("status")
            if existing_status in {"BLOCKED", "FAILED", "COMPLETED"}:
                result["status"] = existing_status
            elif result.get("approval_required") and not result.get("approved", False):
                result["status"] = "BLOCKED"
            elif result.get("error") or str(result.get("final_output", "")).startswith("[ERROR]"):
                result["status"] = "FAILED"
            else:
                result["status"] = "COMPLETED"
            return result
        except BaseException as error:
            graph_error = error
            state["error"] = str(error)
            state["status"] = "FAILED"
            result = state
            raise
        finally:
            try:
                self._persist_log(result)
            except Exception as persistence_error:
                persistence_message = f"run log persistence failed: {persistence_error}"
                # Keep the fallback safe even if a future caller changes the
                # graph-result validation above.
                if isinstance(result, dict):
                    result["logging_error"] = persistence_message
                else:
                    state["logging_error"] = persistence_message
                    result = state
                if graph_error is None:
                    result["status"] = "FAILED"
                    result["error"] = persistence_message
                    raise RuntimeError(persistence_message) from persistence_error
                # Preserve the graph's original exception while making the
                # secondary durability failure visible to the caller's logs.
                print(persistence_message, file=sys.stderr)

    def _resolve_log_path(self, state: GraphState) -> Path:
        """Build a semantic log filename from workflow metadata and the run subject."""
        run_id = state.get("run_id", "unknown")
        workflow_name = state.get("workflow_name")
        subject = state.get("log_title") or state.get("topic") or state.get("user_brief") or run_id
        filename = build_semantic_run_filename(
            run_id=run_id,
            subject=redact_sensitive_text(str(subject)),
            workflow_name=str(workflow_name) if workflow_name else None,
            extension=".json",
        )
        return self.log_dir / filename

    def _persist_log(self, state: GraphState) -> Path:
        """Write run metadata and steps to disk atomically with 0600 permissions."""
        run_id = state.get("run_id", "unknown")
        log_path = self._resolve_log_path(state)
        state["log_path"] = str(log_path)
        log = {
            "run_id": run_id,
            "status": state.get("status", "UNKNOWN"),
            "log_path": str(log_path),
            "completed_at": datetime.now(timezone.utc).isoformat(),
            "steps": state.get("steps", []),
            "state": {k: v for k, v in state.items() if k not in {"steps"}},
        }
        write_private_json_atomic(log_path, log)
        return log_path


def build_state_graph() -> StateGraph:
    """Helper to start a typed StateGraph."""
    return StateGraph(GraphState)
