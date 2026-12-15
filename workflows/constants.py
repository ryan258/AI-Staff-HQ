"""Workflow constants and specialist slug definitions.

This module centralizes specialist slugs used across workflows to avoid
magic strings and enable easier refactoring if specialists are renamed.
"""

from pathlib import Path
from typing import Collection, Set

from tools.engine.roster import get_specialist_slugs


# Configuration Constants
CACHE_KEY_SEPARATOR = "::"



class GraphNodes:
    """Constants for LangGraph node names."""
    PLANNING = "planning"
    CAPABILITY_MATCHING = "capability_matching"
    EXECUTION_PLANNING = "execution_planning"
    WAVE_EXECUTION = "wave_execution"
    SYNTHESIS = "synthesis"


class SpecialistSlugs:
    """Specialist slugs referenced by code; each must match a YAML filename in staff/.

    Only slugs the code uses live here; add one when code needs it.
    """
    CHIEF_OF_STAFF = "chief-of-staff"
    MARKET_ANALYST = "market-analyst"
    CREATIVE_STRATEGIST = "creative-strategist"
    SOFTWARE_ARCHITECT = "software-architect"
    QUALITY_CONTROL_SPECIALIST = "quality-control-specialist"
    TOOLMAKER = "toolmaker"


def get_available_specialists(
    staff_dir: Path,
    *,
    tiers: Collection[str] | None = None,
) -> Set[str]:
    """Get set of all available specialist slugs from staff directory.

    Args:
        staff_dir: Path to staff/ directory
        tiers: Optional roster tiers to include

    Returns:
        Set of specialist slugs (YAML filenames without extension)
    """
    return set(get_specialist_slugs(staff_dir, tiers=tiers))
