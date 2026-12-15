"""Capability indexing for dynamic specialist selection in swarm orchestration."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Collection, Dict, List, Optional, Tuple

import yaml

from tools.engine.roster import iter_specialist_records


# Field weights for word matching: a word in the role title says more than one
# buried in a task list.
_ROLE_WEIGHT = 3.0
_CAPABILITY_WEIGHT = 2.0
_EXPERTISE_WEIGHT = 1.5
_DETAIL_WEIGHT = 1.0
# Below exact capability-name matches (1.0).
_MAX_WORD_SCORE = 0.95
_MIN_WORD_SCORE = 0.1

_STOPWORDS = {"a", "an", "and", "for", "in", "of", "on", "or", "the", "to", "with"}
# ponytail: tiny abbreviation table; extend when a real brief uses another.
_ABBREVIATIONS = {
    "qa": "quality assurance",
    "ux": "user experience",
    "ui": "user interface",
    "dx": "developer experience",
    "seo": "search engine optimization",
}
_SUFFIXES = ("ization", "ation", "ments", "ment", "ings", "ing", "ures", "ure",
             "ers", "er", "ies", "es", "s", "ed", "ity", "al")


def _stem(word: str) -> str:
    """Crude suffix strip so architecture/architect and planning/plan meet."""
    for suffix in _SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            word = word[: -len(suffix)]
            if len(word) > 3 and word[-1] == word[-2] and word[-1] not in "aeiou":
                word = word[:-1]  # plann -> plan, stopp -> stop
            break
    return word


def capability_terms(text: str) -> List[str]:
    """Lowercase, expand abbreviations, drop stopwords, stem."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    expanded = " ".join(_ABBREVIATIONS.get(word, word) for word in words).split()
    return [_stem(word) for word in expanded if word not in _STOPWORDS]


@dataclass
class SpecialistMetadata:
    """Metadata about a specialist extracted from YAML."""

    slug: str
    file_path: Path
    role: str
    capabilities: List[str]  # Capability names from core_capabilities
    expertise: List[str]  # From core_identity.expertise
    department: str
    # Stemmed word -> strongest field weight it appears in.
    terms: Dict[str, float] = field(default_factory=dict)

    def __post_init__(self):
        """Normalize all text fields to lowercase for matching."""
        self.capabilities = [c.lower() for c in self.capabilities]
        self.expertise = [e.lower() for e in self.expertise]


@dataclass
class CapabilityMatch:
    """A scored match between a required capability and a specialist."""

    specialist_slug: str
    score: float
    match_type: str  # 'exact', 'fuzzy', 'expertise', 'department'
    matched_on: Optional[str] = None  # What capability/expertise triggered the match


class CapabilityIndex:
    """Index of all specialists and their capabilities for dynamic matching."""

    def __init__(
        self,
        staff_dir: Path,
        *,
        allowed_tiers: Collection[str] | None = None,
    ):
        """
        Initialize the capability index by parsing all specialist YAMLs.

        Args:
            staff_dir: Path to the staff directory containing specialist YAMLs
            allowed_tiers: Optional roster tiers to index
        """
        self.staff_dir = staff_dir
        self.allowed_tiers = allowed_tiers
        self.specialists: Dict[str, SpecialistMetadata] = {}
        self.capability_map: Dict[str, List[str]] = {}  # capability → [slugs]
        self.expertise_map: Dict[str, List[str]] = {}  # expertise → [slugs]
        self._document_frequency: Optional[Dict[str, int]] = None

        self._build_index()

    def _build_index(self) -> None:
        """Parse all YAML files and build the index."""
        if not self.staff_dir.exists():
            raise FileNotFoundError(f"Staff directory not found: {self.staff_dir}")

        for record in iter_specialist_records(self.staff_dir, tiers=self.allowed_tiers):
            try:
                metadata = self._parse_specialist_yaml(record.path, record.department)
                if metadata:
                    self.specialists[metadata.slug] = metadata
                    self._add_to_maps(metadata)
            except Exception as e:
                # Log but don't fail - continue indexing other specialists
                print(f"Warning: Failed to parse {record.path}: {e}")

    def _parse_specialist_yaml(self, yaml_file: Path, department: str) -> Optional[SpecialistMetadata]:
        """
        Parse a single specialist YAML file.

        Args:
            yaml_file: Path to the YAML file
            department: Department name (from directory)

        Returns:
            SpecialistMetadata or None if parsing fails
        """
        with open(yaml_file, 'r', encoding='utf-8') as f:
            try:
                data = yaml.safe_load(f)
            except yaml.YAMLError:
                return None

        if not data:
            return None

        # Extract slug from filename
        slug = yaml_file.stem

        # Extract role from core_identity
        core_identity = data.get('core_identity', {})
        role = core_identity.get('role', 'Unknown')

        # Extract expertise from core_identity
        expertise = core_identity.get('expertise', [])
        if not isinstance(expertise, list):
            expertise = []

        # Extract capability names from core_capabilities
        core_capabilities = data.get('core_capabilities', [])
        capabilities = []

        if isinstance(core_capabilities, list):
            for cap in core_capabilities:
                if isinstance(cap, dict):
                    cap_name = cap.get('name', '')
                    if cap_name:
                        capabilities.append(cap_name)
                elif isinstance(cap, str):
                    # Some YAMLs might have simple string capabilities
                    capabilities.append(cap)

        details: List[str] = []
        for cap in core_capabilities if isinstance(core_capabilities, list) else []:
            if isinstance(cap, dict):
                details.append(str(cap.get('description') or ''))
                details.extend(str(task) for task in cap.get('tasks') or [])

        terms: Dict[str, float] = {}
        for weight, texts in (
            (_DETAIL_WEIGHT, details),
            (_EXPERTISE_WEIGHT, [str(item) for item in expertise]),
            (_CAPABILITY_WEIGHT, capabilities),
            (_ROLE_WEIGHT, [slug.replace('-', ' '), str(role)]),
        ):
            for text in texts:
                for term in capability_terms(text):
                    terms[term] = max(weight, terms.get(term, 0.0))

        return SpecialistMetadata(
            slug=slug,
            file_path=yaml_file,
            role=role,
            capabilities=capabilities,
            expertise=expertise,
            department=department,
            terms=terms,
        )

    def _add_to_maps(self, metadata: SpecialistMetadata) -> None:
        """Add specialist to capability and expertise reverse indexes."""
        # Add to capability map
        for capability in metadata.capabilities:
            if capability not in self.capability_map:
                self.capability_map[capability] = []
            self.capability_map[capability].append(metadata.slug)

        # Add to expertise map
        for exp in metadata.expertise:
            if exp not in self.expertise_map:
                self.expertise_map[exp] = []
            self.expertise_map[exp].append(metadata.slug)

    def match_specialists(
        self,
        required_capabilities: List[str],
        *,
        min_score: float = 0.3,
        max_results: int = 5,
    ) -> List[Tuple[str, float]]:
        """
        Match required capabilities to specialists with scoring.

        Args:
            required_capabilities: List of required capability descriptions
            min_score: Minimum score threshold (0.0-1.0)
            max_results: Maximum number of results to return

        Returns:
            List of (specialist_slug, score) tuples, sorted by score descending

        Scoring rewards *coverage*: a specialist's score is the mean of its best
        match against each required capability, so a specialist that covers all
        of a task's capabilities outranks one that only nails a single one. A
        small bonus favors broader coverage when mean scores tie.
        """
        # Normalize required capabilities
        required_capabilities = [c.lower().strip() for c in required_capabilities if c and c.strip()]
        if not required_capabilities:
            return []

        # For each specialist, track the best score per required capability.
        best_per_cap: Dict[str, Dict[int, float]] = {}

        for cap_idx, req_cap in enumerate(required_capabilities):
            for match in self._match_single_capability(req_cap):
                slug = match.specialist_slug
                per_cap = best_per_cap.setdefault(slug, {})
                if match.score > per_cap.get(cap_idx, 0.0):
                    per_cap[cap_idx] = match.score

        total_caps = len(required_capabilities)
        results: List[Tuple[str, float]] = []
        for slug, per_cap in best_per_cap.items():
            covered = len(per_cap)
            mean_score = sum(per_cap.values()) / total_caps
            # Tie-breaker bonus (<=0.05) for covering more distinct capabilities.
            coverage_bonus = 0.05 * (covered / total_caps)
            score = min(1.0, mean_score + coverage_bonus)
            if score >= min_score:
                results.append((slug, score))

        # Score first, then slug, so ties are reproducible.
        results.sort(key=lambda x: (-x[1], x[0]))
        return results[:max_results]

    def assign(self, task, *, min_score: float, fallback: str) -> str:
        """Set ``task.assigned_specialist`` and ``task.candidate_specialists``.

        A planner pick on the indexed roster wins; otherwise the best word
        match; otherwise ``fallback``. Every candidate carries its real
        word-match score, so metrics and fallback choice read the same numbers.
        Returns how the specialist was chosen: "planner", "match", or "fallback".
        """
        scored = self.match_specialists(
            task.required_capabilities, min_score=0.0, max_results=len(self.specialists)
        )
        scores = dict(scored)
        matches = [match for match in scored if match[1] >= min_score][:3]
        suggested = getattr(task, "suggested_specialist", None)
        if suggested in self.specialists:
            task.assigned_specialist = suggested
            task.candidate_specialists = [(suggested, scores.get(suggested, 0.0))] + [
                match for match in matches if match[0] != suggested
            ][:2]
            return "planner"
        if matches:
            task.assigned_specialist = matches[0][0]
            task.candidate_specialists = matches
            return "match"
        task.assigned_specialist = fallback
        task.candidate_specialists = [(fallback, 0.0)]
        return "fallback"

    def _idf(self, term: str) -> float:
        """Rarer words across the indexed roster count for more."""
        if self._document_frequency is None:
            frequency: Dict[str, int] = {}
            for metadata in self.specialists.values():
                for known in metadata.terms:
                    frequency[known] = frequency.get(known, 0) + 1
            self._document_frequency = frequency
        total = len(self.specialists)
        return math.log((total + 1) / (self._document_frequency.get(term, 0) + 0.5))

    def _match_single_capability(self, required_cap: str) -> List[CapabilityMatch]:
        """
        Match a single required capability against all specialists.

        Scoring:
        - 1.0: exact capability-name match
        - up to 0.95: IDF-weighted word overlap with the specialist's role
          title (weight 3), capability names (2), expertise (1.5), and
          capability descriptions/tasks (1). Words no specialist uses still
          count in the denominator, so an unrelated request scores low.
        """
        exact = set(self.capability_map.get(required_cap, []))
        terms = capability_terms(required_cap)
        weights = {term: self._idf(term) for term in terms}
        denominator = _ROLE_WEIGHT * sum(weights.values())

        matches: List[CapabilityMatch] = []
        for slug, metadata in self.specialists.items():
            if slug in exact:
                matches.append(CapabilityMatch(slug, 1.0, 'exact', required_cap))
                continue
            if not denominator:
                continue
            overlap = [term for term in terms if term in metadata.terms]
            score = _MAX_WORD_SCORE * sum(
                weights[term] * metadata.terms[term] for term in overlap
            ) / denominator
            if score >= _MIN_WORD_SCORE:
                matches.append(CapabilityMatch(slug, score, 'words', ", ".join(overlap)))
        return matches

    def get_specialist_metadata(self, slug: str) -> Optional[SpecialistMetadata]:
        """Get metadata for a specific specialist."""
        return self.specialists.get(slug)

    def list_all_specialists(self) -> List[str]:
        """Get list of all specialist slugs."""
        return list(self.specialists.keys())

    def get_statistics(self) -> Dict[str, int]:
        """Get index statistics for debugging."""
        return {
            'total_specialists': len(self.specialists),
            'total_capabilities': len(self.capability_map),
            'total_expertise_areas': len(self.expertise_map),
            'departments': len(set(m.department for m in self.specialists.values())),
        }
