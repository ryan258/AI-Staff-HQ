# Model selection and execution limits

Use one specialist when it can complete the task. Use the Planning Swarm when
separate contributions or dependencies justify additional calls. A larger model
or a larger team is a choice to evaluate against the actual task, not a quality
guarantee.

## Configuration

Keep credentials in the private `.env` file. Use [.env.example](.env.example) for
setting names and defaults. Model clients come from `ModelRouter.create_llm`,
which applies the configured timeout, retry count, and OpenRouter fallbacks.

Model selection follows this order:

1. Runtime `--model` / `model_override`.
2. Enabled budget mode with a nonempty model.
3. Exact role match in `role_routing`.
4. Department match in `department_routing`.
5. `DEFAULT_MODEL` from the environment or `.env`.

Routing lives in [config/model_routing.yaml](config/model_routing.yaml). The
package-local file takes precedence over a working-directory copy. Role keys
match the full `core_identity.role` value in a specialist YAML file. Empty role
and department mappings mean ordinary calls use `DEFAULT_MODEL`.

For a one-run override, replace `VERIFIED_MODEL_ID` with a current catalog ID:

```bash
uv run tools/activate.py copywriter --model "VERIFIED_MODEL_ID" -q "Revise this paragraph."
uv run workflows/planning_swarm.py "Plan my local writing tool" --model "VERIFIED_MODEL_ID"
```

Python callers pass `model_override` to `SwarmRunner`; `SwarmConfig` does not own
model selection. Budget mode forces one model across roles unless an explicit
runtime override is present. Avoid enabling it merely to choose an ordinary
default.

## Provider and model availability

OpenRouter is preferred when `OPENROUTER_API_KEY` is present. If it is absent,
`OPENAI_API_KEY` enables direct OpenAI access; use a native OpenAI model ID for
that route. A direct Anthropic key is accepted as configuration but is not a
supported client route.

The example default is `nvidia/nemotron-3-super-120b-a12b:free`. The bundled
fallbacks are `nvidia/nemotron-3-ultra-550b-a55b:free` and
`google/gemma-4-31b-it:free`. All three were listed with zero input/output pricing
in the [OpenRouter model catalog](https://openrouter.ai/api/v1/models) on
**2026-10-21**. That is catalog evidence, not a successful request or a guarantee
of availability. No live model comparison was run for this refresh.

Before changing a model, check its current ID, supported parameters, context
window, pricing, and provider endpoints. `available_models` in the routing file
is advisory metadata, not a live catalog or an enforced capability check. Do not
treat historical model rankings or metadata as current acceptance evidence.

OpenRouter receives the selected model and configured fallback chain. A runtime
override changes the first choice; it does not disable fallbacks. The actual
model may differ from the requested model. Keep every fallback free if free-only
operation is intended. Direct OpenAI calls do not use this chain. See
[OpenRouter fallback behavior](https://openrouter.ai/docs/guides/routing/model-fallbacks).

## Bound work and context

| Setting | Default | Meaning |
| --- | --- | --- |
| `REQUEST_TIMEOUT_SECONDS` | `120` | Timeout for an individual provider request; positive and finite. |
| `MAX_RETRIES` | `2` | Nonnegative client retry count. |
| `AGENT_MODEL_CALL_LIMIT` | `8` | Maximum model calls per tool-agent query. |
| `AGENT_TOOL_CALL_LIMIT` | `16` | Maximum tool calls per tool-agent query. |
| `AGENT_RECURSION_LIMIT` | `64` | LangGraph step backstop per tool-agent query. |
| `PROMPT_INCLUDE_REFERENCE` | `false` | Add persona, deep expertise, collaborator, and example-request appendices. |
| `MAX_HISTORY_TURNS` | `20` | Recent conversation window used for model context. |
| `MAX_CONTEXT_TOKENS` | `32000` | Configured context target; see state handling for trimming behavior. |

Tool-agent limits must be positive. They reset for each query and apply to both
ordinary and token-limited agent execution. Exceeding one raises a query error;
partial work is not returned as a completed answer. Tools already executed may
have effects; limits do not roll them back. Request retries and OpenRouter
provider fallbacks can make additional network attempts within a model call.
These settings are not a currency budget or a total wall-clock deadline.

Compact prompts retain the specialist's role, expertise, capabilities, workflows,
quality standards, and grounding. They ask for direct results, explicit
assumptions, and minimal clarification. Full reference material remains in the
YAML and can be included with `PROMPT_INCLUDE_REFERENCE=true`. Both plain and
tool-agent queries use the current system prompt when resuming; saved transcript
history is preserved.

The Planning Swarm also accepts `--budget` for its token accounting and
`--max-parallel` to limit concurrency. Token estimates and provider-reported
usage are distinct from billing; check actual provider charges when cost matters.

## Verification and maintenance

The dependency floors match the locked v1 framework APIs used by `create_agent`
and the call-limit middleware. Keep `pyproject.toml` and `uv.lock` in sync; do not
upgrade packages solely because a newer version exists.

Use focused offline tests for prompts, configuration, routing, and query errors.
The [planning fixture guide](docs/planning_swarm_evals.md) explains deterministic
checks separately from live model capture. Judge answer usefulness with a small,
deliberate live comparison only when authorized; fewer prompt characters and
passing fixtures alone do not establish better answers.

Implementation references: [LangChain v1 migration](https://docs.langchain.com/oss/python/migrate/langchain-v1),
[context engineering](https://docs.langchain.com/oss/python/langchain/context-engineering),
and [call-limit middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-call-limit).
