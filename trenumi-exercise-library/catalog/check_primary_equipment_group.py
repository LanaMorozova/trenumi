#!/usr/bin/env python3
"""Check primary_equipment_group in the Trenumi exercise catalogue.

Fails unless every exercise has primary_equipment_group, the value is one of
the exercise's own equipment_groups and one of the approved categories in
exercise_option_dictionary.json, and «Лава» is the value only when it is the
exercise's only category. The two exercises the rule does not cover keep the
owner's decision of 2026-12-09, and any other exercise outside the rule fails,
because its main category is the owner's call.

Usage: python3 check_primary_equipment_group.py [catalog.json [dictionary.json]]
Standard library only.
"""

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CATALOG = HERE / "trenumi_exercises_catalog_v3_with_video_links.json"
DICTIONARY = HERE / "exercise_option_dictionary.json"
BENCH = "Лава"
OWNER_DECISIONS = {"TR-EX-0034": "Гантелі", "TR-EX-0096": "Турнік"}


def main(argv):
    catalog_path = Path(argv[1]) if len(argv) > 1 else CATALOG
    dictionary_path = Path(argv[2]) if len(argv) > 2 else DICTIONARY
    exercises = json.loads(catalog_path.read_text(encoding="utf-8"))["exercises"]
    approved = json.loads(dictionary_path.read_text(encoding="utf-8"))["equipment_items"]

    errors = []
    rules = Counter()
    values = Counter()
    for ex in exercises:
        ex_id = ex.get("id")
        groups = ex.get("equipment_groups") or []
        value = ex.get("primary_equipment_group")
        if not isinstance(value, str):
            errors.append(f"{ex_id}: primary_equipment_group is missing or not a string")
            continue
        values[value] += 1
        if value not in groups:
            errors.append(f"{ex_id}: {value} is not one of its equipment_groups {groups}")
        if value not in approved:
            errors.append(f"{ex_id}: {value} is not an approved category in the dictionary")
        if value == BENCH and groups != [BENCH]:
            errors.append(f"{ex_id}: {BENCH} is the value but not the only category {groups}")
        if ex_id in OWNER_DECISIONS:
            rules["owner decision 2026-12-09"] += 1
            if value != OWNER_DECISIONS[ex_id]:
                errors.append(f"{ex_id}: owner decision is {OWNER_DECISIONS[ex_id]}, found {value}")
        elif len(groups) == 1:
            rules[f"one category ({BENCH} alone)" if value == BENCH else "one category"] += 1
        elif len(groups) == 2 and BENCH in groups:
            rules[f"{BENCH} + one other category"] += 1
        else:
            errors.append(f"{ex_id}: {groups} is outside the rule, ask the owner")

    print(f"Catalogue:  {catalog_path.name}, {len(exercises)} exercises")
    print(f"Dictionary: {dictionary_path.name}, {len(approved)} approved categories")
    print("By rule:")
    for name, count in sorted(rules.items()):
        print(f"  {count:4d}  {name}")
    print("By value (dictionary order):")
    for name in approved:
        print(f"  {values[name]:4d}  {name}")
    if errors:
        print(f"FAILED: {len(errors)} error(s)")
        for line in errors:
            print(f"  {line}")
        return 1
    print(f"OK: all {len(exercises)} exercises have a valid primary_equipment_group")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
