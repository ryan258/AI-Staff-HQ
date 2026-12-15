#!/usr/bin/env python3
"""Validate specialist YAML files against the runtime Pydantic schema.

This uses the same `SpecialistSchema` the engine loads at activation time, so a
file that passes here is guaranteed to load at runtime (no more split-brain
between a loose 3-key check and the real schema).
"""

import os
import sys
import glob
import argparse
from pathlib import Path
from typing import List, Optional, Sequence

import yaml
from pydantic import ValidationError

# Allow running both as a module and as a standalone script.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.engine.roster import load_roster_config
from tools.engine.schemas import SpecialistSchema


def _slug(name: str) -> str:
    return "-".join(str(name).lower().replace("&", " ").split())


def roster_warnings(filepath: str, schema: SpecialistSchema) -> tuple[List[str], List[str]]:
    """Return (errors, warnings) that need the rest of the roster.

    Errors: an active specialist missing decision_rules, does_not_own or
    escalate_when (the persona contract; the bar for the active tier). Warnings: a file missing from config/specialist_roster.yaml
    (it silently becomes experimental) and collaborators that name no
    specialist on disk.
    """
    path = Path(filepath).resolve()
    slug = path.stem
    roster = load_roster_config()
    errors: List[str] = []
    warnings: List[str] = []
    listed = [tier for tier in ("active", "experimental", "archived") if slug in getattr(roster, tier)]
    if not listed:
        warnings.append("not listed in config/specialist_roster.yaml; it loads as experimental")
    if "active" in listed:
        # The persona contract the blog teaches: rules, refusals, escalation.
        for field in ("decision_rules", "does_not_own", "escalate_when"):
            if not getattr(schema, field):
                errors.append(f"active specialists need {field}")

    staff_dir = path.parent.parent
    if staff_dir.name == "staff":
        known = {yaml_file.stem for yaml_file in staff_dir.rglob("*.yaml")}
        points = schema.integration_points
        named = list(points.primary_collaborations or []) + list(points.secondary_collaborations or [])
        unknown = sorted({name for name in named if _slug(name) not in known})
        if unknown:
            warnings.append("collaborators with no specialist file: " + ", ".join(unknown))
    return errors, warnings


def validate_specialist(filepath: str) -> bool:
    """Validate a single specialist YAML file against SpecialistSchema."""
    try:
        with open(filepath, "r") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        print(f"❌ {filepath}: Invalid YAML - {e}")
        return False
    except OSError as e:
        print(f"❌ {filepath}: Could not read file - {e}")
        return False

    if not data:
        print(f"❌ {filepath}: Empty file")
        return False

    try:
        schema = SpecialistSchema(**data)
    except ValidationError as e:
        # Summarize the first few field errors for a readable report.
        errors = e.errors()
        summary = "; ".join(
            f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}"
            for err in errors[:5]
        )
        more = f" (+{len(errors) - 5} more)" if len(errors) > 5 else ""
        print(f"❌ {filepath}: Schema validation failed - {summary}{more}")
        return False
    except TypeError as e:
        print(f"❌ {filepath}: Malformed structure - {e}")
        return False

    errors, warnings = roster_warnings(filepath, schema)
    for warning in warnings:
        print(f"⚠️  {filepath}: {warning}")
    if errors:
        print(f"❌ {filepath}: " + "; ".join(errors))
        return False

    print(f"✅ {filepath}: Valid")
    return True


def main(argv: Optional[Sequence[str]] = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "files",
        nargs="*",
        metavar="FILE",
        help="Specialist YAML file(s) to validate; omit to validate the entire staff roster.",
    )
    args = parser.parse_args(argv)

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    staff_dir = os.path.join(base_dir, "staff")

    if args.files:
        yaml_files = args.files
        print(f"\U0001f50d Validating {len(yaml_files)} selected specialist file(s)...\n")
    else:
        yaml_files = glob.glob(os.path.join(staff_dir, "**", "*.yaml"), recursive=True)
        print(f"\U0001f50d Validating {len(yaml_files)} specialists in {staff_dir}...\n")

    passed = 0
    failed = 0

    for file in sorted(yaml_files):
        if validate_specialist(file):
            passed += 1
        else:
            failed += 1

    print(f"\n\U0001f4ca Result: {passed} Passed, {failed} Failed")

    sys.exit(1 if failed > 0 else 0)


if __name__ == "__main__":
    main()
