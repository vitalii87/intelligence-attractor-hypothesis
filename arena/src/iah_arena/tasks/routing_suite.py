"""Offline evaluation of frozen routing cases and candidate JSON answers."""

import argparse
import hashlib
import json
from pathlib import Path

from .routing import RoutingCase, optimal_cost, score_path


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def _parse_case(raw):
    if not isinstance(raw, dict) or set(raw) != {"nodes", "edges", "source", "target"}:
        raise ValueError("case requires nodes, edges, source and target")
    if not isinstance(raw["edges"], list) or any(
        not isinstance(edge, list) for edge in raw["edges"]
    ):
        raise ValueError("edges must be an array of arrays")
    return RoutingCase(raw["nodes"], tuple(map(tuple, raw["edges"])),
                       raw["source"], raw["target"])


def evaluate_suite(suite, answers):
    """Evaluate answer coverage and per-case scores without executing candidate code."""
    for name, value in (("suite", suite), ("answers", answers)):
        if not isinstance(value, dict) or any(
            not isinstance(key, str) or not key.strip() for key in value
        ):
            raise ValueError(f"{name} must be a JSON object keyed by nonempty case IDs")
    if not suite:
        raise ValueError("suite must contain at least one case")
    unknown = sorted(answers.keys() - suite.keys())
    if unknown:
        raise ValueError(f"answers contain unknown case IDs: {unknown}")

    cases = {key: _parse_case(suite[key]) for key in sorted(suite)}
    manifest = {key: case.as_dict() for key, case in cases.items()}
    encoded = json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode("utf-8")
    results = {}
    for key, case in cases.items():
        present = key in answers
        answer = answers.get(key)
        score = score_path(case, answer) if present else {
            "valid": False, "optimal": False, "quality": None, "path_cost": None,
            "optimal_cost": optimal_cost(case), "additive_regret": None,
            "reason": "missing_answer",
        }
        results[key] = {**score, "case_sha256": case.digest,
                        "answer_present": present, "answer": answer}

    strata = {}
    for name, reachable in (("reachable", True), ("unreachable", False)):
        rows = [row for row in results.values()
                if (row["optimal_cost"] is not None) == reachable]
        strata[name] = {
            "expected": len(rows),
            "answered": sum(row["answer_present"] for row in rows),
            "valid": sum(row["valid"] for row in rows),
            "optimal": sum(row["optimal"] for row in rows),
        }
    return {
        "schema_version": "arena-routing-evaluation-v1",
        "suite_sha256": hashlib.sha256(encoded).hexdigest(),
        "strata": strata,
        "cases": results,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", type=Path)
    parser.add_argument("answers", type=Path)
    args = parser.parse_args(argv)
    try:
        suite = json.loads(args.suite.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)
        answers = json.loads(args.answers.read_text(encoding="utf-8"), object_pairs_hook=_unique_object)
        report = evaluate_suite(suite, answers)
        rendered = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
    print(rendered)


if __name__ == "__main__":
    main()
