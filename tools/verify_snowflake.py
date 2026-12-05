#!/usr/bin/env python3
"""Offline structural validation plus explicitly scoped reference traversal.

This program reads a public JSON graph. It does not call an LLM, memory service,
remote node, or private capsule. Passing it is not model cold-start evidence.
"""
from __future__ import annotations

import argparse
from collections import Counter, deque
from datetime import datetime, timezone
import copy
import hashlib
import json
import re
from pathlib import Path
import platform
import sys
import unicodedata


def canonical_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def normalize(key):
    return " ".join(unicodedata.normalize("NFC", key).casefold().split())


def walk_all(cells, start, removed_edges=()):
    removed_edges = set(removed_edges)
    distances = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for child in cells[node]["children"]:
            if (node, child) not in removed_edges and child not in distances:
                distances[child] = distances[node] + 1
                queue.append(child)
    return distances


def retrieve_reference(graph, query, *, depth=2, cards=7, utf8_bytes=12000):
    """Deterministic BFS, not the project's previously executed runtime.

    Depth 0 selects only the root; 0 cards or 0 bytes returns no cards.
    Keys use NFC, Unicode casefold, and whitespace normalization.
    Byte budget includes the canonical JSON array of {id, card} entries.
    An empty result has 0 emitted card bytes. Stop before the first overflow;
    do not skip a card to select smaller later cards. De-duplicate at enqueue.
    """
    limits = (depth, cards, utf8_bytes)
    if any(type(x) is not int or x < 0 for x in limits):
        raise ValueError("budgets must be nonnegative integers")
    index = {normalize(k): v for k, v in graph["index"].items()}
    query_key = normalize(query)
    raw_candidates = graph.get("candidate_aliases", {})
    if not isinstance(raw_candidates, dict):
        return {"status": "INVALID_GRAPH", "ids": [], "payload_bytes": 0,
                "visited": 0, "enqueued": 0, "max_depth": None}
    candidates = {normalize(k): value for k, value in raw_candidates.items()}
    # Fail closed even if malformed data accidentally duplicates a candidate in index.
    if query_key in candidates:
        candidate = candidates[query_key]
        target = candidate.get("target") if isinstance(candidate, dict) else None
        return {"status": "NEEDS_DISAMBIGUATION", "ids": [], "payload_bytes": 0,
                "visited": 0, "enqueued": 0, "max_depth": None,
                "candidate_alias": query_key, "candidate_target": target}
    root = index.get(query_key)
    if root is None:
        return {"status": "UNKNOWN", "ids": [], "payload_bytes": 0,
                "visited": 0, "enqueued": 0, "max_depth": None}
    if not cards or not utf8_bytes:
        return {"status": "EMPTY_BUDGET", "ids": [], "payload_bytes": 0,
                "visited": 0, "enqueued": 0, "max_depth": None}
    queue = deque([(root, 0)])
    seen = {root}
    selected, levels = [], []
    visited = 0
    while queue and len(selected) < cards:
        node, level = queue.popleft()
        visited += 1
        entry = {"id": node, "card": graph["cells"][node]}
        candidate = selected + [entry]
        if len(canonical_bytes(candidate)) > utf8_bytes:
            break
        selected.append(entry)
        levels.append(level)
        if level < depth:
            for child in graph["cells"][node]["children"]:
                if child not in seen:
                    seen.add(child)
                    queue.append((child, level + 1))
    return {"status": "CARDS" if selected else "EMPTY_BUDGET",
            "ids": [x["id"] for x in selected],
            "payload_bytes": len(canonical_bytes(selected)) if selected else 0,
            "visited": visited, "enqueued": len(seen),
            "max_depth": max(levels) if levels else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expected-git-blob")
    parser.add_argument("--source-commit", help="Exact input-source commit, if known; otherwise omitted")
    parser.add_argument("--source-repository", help="Repository name, if the input has a known repository")
    args = parser.parse_args()
    if args.source_commit and not re.fullmatch(r"[0-9a-fA-F]{40}", args.source_commit):
        parser.error("--source-commit must be a full 40-hex commit SHA")
    raw = args.graph.read_bytes()
    duplicate_keys = []

    def object_pairs(pairs):
        counts = Counter(k for k, _ in pairs)
        duplicate_keys.extend(k for k, n in counts.items() if n > 1)
        return dict(pairs)

    graph = json.loads(raw, object_pairs_hook=object_pairs)
    cells, index = graph["cells"], graph["index"]
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    checks = []

    def check(group, name, ok, evidence):
        checks.append({"group": group, "name": name,
                       "status": "PASS" if ok else "FAIL", "evidence": evidence})

    if args.expected_git_blob is not None:
        check("source", "git_blob_matches_pinned_source", blob == args.expected_git_blob,
              {"actual": blob, "expected": args.expected_git_blob})
    check("source", "no_duplicate_json_keys", not duplicate_keys, duplicate_keys)
    check("source", "json_roundtrip", json.loads(canonical_bytes(graph)) == graph,
          "UTF-8 canonical JSON roundtrip preserves the decoded value")

    invalid_cards = []
    for key, card in cells.items():
        semantic, retrieval = card.get("semantic", {}), card.get("retrieval", {})
        ok = (isinstance(key, str) and bool(key)
              and isinstance(semantic.get("text"), str) and bool(semantic["text"])
              and isinstance(semantic.get("source"), str) and bool(semantic["source"])
              and isinstance(semantic.get("keys"), list)
              and all(isinstance(x, str) and x for x in semantic["keys"])
              and isinstance(retrieval.get("aliases"), list)
              and all(isinstance(x, str) and x for x in retrieval["aliases"])
              and isinstance(card.get("process"), str)
              and isinstance(card.get("children"), list))
        if not ok:
            invalid_cards.append(key)
    check("schema", "card_shape_and_nonempty_text", not invalid_cards, invalid_cards)
    invalid_index = {key: value for key, value in index.items() if value not in cells}
    normalized = {}
    collisions = []
    for key, value in index.items():
        nk = normalize(key)
        if nk in normalized and normalized[nk] != value:
            collisions.append({"key": nk, "targets": [normalized[nk], value]})
        normalized[nk] = value
    check("schema", "index_targets_and_normalized_collisions",
          not invalid_index and not collisions,
          {"invalid_targets": invalid_index, "collisions": collisions})
    alias_errors = []
    for key, card in cells.items():
        aliases = card["retrieval"]["aliases"]
        for alias in aliases + card["semantic"]["keys"]:
            if normalized.get(normalize(alias)) != key:
                alias_errors.append({"card": key, "alias": alias})
        if len(aliases) != len(set(map(normalize, aliases))):
            alias_errors.append({"card": key, "error": "duplicate_alias"})
    check("schema", "all_card_aliases_and_keys_resolve", not alias_errors, alias_errors)
    edge_errors = []
    for key, card in cells.items():
        if len(card["children"]) != len(set(card["children"])):
            edge_errors.append({"from": key, "error": "duplicate_target"})
        edge_errors.extend({"from": key, "to": child, "error": "missing_target"}
                           for child in card["children"] if child not in cells)
    check("schema", "edge_targets_and_duplicates", not edge_errors, edge_errors)
    anchors = graph.get("source_anchors", {})
    anchor_errors = []
    for key, card in cells.items():
        refs = card.get("source_anchor_ids")
        if not isinstance(refs, list) or not refs or not all(isinstance(x, str) for x in refs):
            anchor_errors.append({"card": key, "error": "missing_or_invalid_anchor_list"})
            continue
        if len(set(refs)) != len(refs):
            anchor_errors.append({"card": key, "error": "duplicate_anchor_id"})
        anchor_errors.extend({"card": key, "missing_anchor": ref} for ref in refs if ref not in anchors)
    for ref, anchor in anchors.items():
        if (not isinstance(anchor, dict)
            or not all(isinstance(anchor.get(k), str) and anchor[k] for k in ("ref", "path", "sha"))
            or not re.fullmatch(r"[0-9a-fA-F]{40}", anchor.get("sha", ""))):
            anchor_errors.append({"anchor": ref, "error": "incomplete_or_invalid_blob_sha"})
    check("schema", "every_card_has_valid_local_source_anchor_ids", not anchor_errors,
          {"cards": len(cells), "errors": anchor_errors})

    candidate_aliases = graph.get("candidate_aliases", {})
    candidate_shape_errors = []
    candidate_collision_errors = []
    candidate_normalized = {}
    if not isinstance(candidate_aliases, dict):
        candidate_shape_errors.append({"error": "candidate_aliases_not_object"})
        candidate_aliases = {}
    card_confirmed_keys = {normalize(alias)
                           for card in cells.values()
                           for alias in card["retrieval"]["aliases"] + card["semantic"]["keys"]}
    for alias, candidate in candidate_aliases.items():
        nk = normalize(alias)
        if not nk or not isinstance(candidate, dict):
            candidate_shape_errors.append({"alias": alias, "error": "invalid_shape"})
            continue
        target, refs = candidate.get("target"), candidate.get("source_anchor_ids")
        if (not isinstance(target, str) or target not in cells
            or candidate.get("status") != "UNCONFIRMED"
            or not isinstance(refs, list) or not refs
            or not all(isinstance(ref, str) and ref in anchors for ref in refs)):
            candidate_shape_errors.append({"alias": alias, "error": "invalid_target_status_or_provenance"})
        elif len(refs) != len(set(refs)):
            candidate_shape_errors.append({"alias": alias, "error": "duplicate_anchor_id"})
        if nk in candidate_normalized:
            candidate_collision_errors.append({"alias": alias, "error": "duplicate_normalized_candidate"})
        candidate_normalized[nk] = candidate
        if nk in normalized or nk in card_confirmed_keys:
            candidate_collision_errors.append({"alias": alias, "error": "also_present_as_confirmed_alias"})
    check("candidate_aliases", "candidate_shape_target_status_and_anchors",
          not candidate_shape_errors, {"count": len(candidate_aliases), "errors": candidate_shape_errors})
    check("candidate_aliases", "candidate_aliases_are_disjoint_after_normalization",
          not candidate_collision_errors, candidate_collision_errors)

    if invalid_cards or invalid_index or edge_errors:
        raise ValueError("Graph shape errors prevent safe traversal; inspect preceding validation")
    distances = walk_all(cells, "quickstart")
    missing = sorted(set(cells) - set(distances))
    check("reachability", "all_cells_reachable_from_quickstart", not missing,
          {"reachable": len(distances), "total": len(cells), "missing": missing,
           "max_shortest_path_depth": max(distances.values())})
    history_location = "historical_progress.tests"
    historical_tests = graph.get("historical_progress", {}).get("tests")
    if historical_tests is None and graph.get("revision", "").startswith("2.3"):
        historical_tests = graph.get("progress", {}).get("tests")
        history_location = "progress.tests (legacy 2.3 input)"
    if (not isinstance(historical_tests, dict)
        or not isinstance(historical_tests.get("correction"), list)
        or not isinstance(historical_tests.get("first_attempt"), dict)):
        check("historical_reconstruction", "historical_fixture_available", False,
              {"location": history_location, "scope": "no historical result inferred from current progress"})
    else:
        changes = historical_tests["correction"]
        removed = [(x["from"], x["to"]) for x in changes]
        before = walk_all(cells, "quickstart", removed)
        prior = historical_tests["first_attempt"]
        historical_missing = sorted(set(cells) - set(before))
        check("historical_reconstruction", "recorded_first_attempt_reachability_reproduced",
              len(before) == prior["reachable"] and historical_missing == sorted(prior["missing"]),
              {"fixture_location": history_location, "removed_edges": removed,
               "reachable": len(before), "missing": historical_missing,
               "scope": "reconstruction from saved correction edges; not a replay of the historical process"})
        check("historical_reconstruction", "recorded_correction_edges_are_present",
              all(a in cells and b in cells[a]["children"] for a, b in removed),
              {"fixture_location": history_location, "edges": removed})

    contract = graph["graph_contract"]
    defaults = retrieve_reference(graph, "быстрый старт", depth=contract["default_depth"],
                                  cards=contract["default_card_limit"],
                                  utf8_bytes=contract["default_utf8_budget"])
    check("reference_runtime", "default_budgets_respected",
          len(defaults["ids"]) <= contract["default_card_limit"]
          and defaults["payload_bytes"] <= contract["default_utf8_budget"]
          and defaults["max_depth"] is not None
          and defaults["max_depth"] <= contract["default_depth"], defaults)
    full = retrieve_reference(graph, "быстрый старт", depth=1000, cards=1000, utf8_bytes=1000000)
    check("reference_runtime", "cycle_deduplication_terminates",
          len(full["ids"]) == len(set(full["ids"])) == len(cells)
          and full["visited"] <= len(cells) and full["enqueued"] <= len(cells), full)
    roots = ["быстрый старт", "искра", "снежинка", "ошибка", "органон",
             "пустой поиск", "познание", "состояние", "память отсутствует"]
    root_cases = {key: retrieve_reference(graph, key) for key in roots}
    check("reference_runtime", "known_queries_and_unknown_do_not_invent_cards",
          all(result["ids"] and result["ids"][0] == normalized[normalize(key)]
              for key, result in root_cases.items() if normalize(key) in normalized)
          and root_cases["память отсутствует"]["status"] == "UNKNOWN"
          and root_cases["память отсутствует"]["ids"] == [], root_cases)
    normalized_query = retrieve_reference(graph, "  БЫСТРЫЙ   СТАРТ\n")
    check("reference_runtime", "normalized_query", normalized_query == retrieve_reference(graph, "быстрый старт"), normalized_query)
    candidate_cases, candidate_failures = [], []
    candidate_exact_cases, candidate_collision_cases = [], []
    if not candidate_shape_errors:
        for alias, candidate in candidate_aliases.items():
            variants = [alias, "  " + alias.upper() + "\n", unicodedata.normalize("NFD", alias)]
            for query in variants:
                for limits in ({}, {"depth": 1000, "cards": 1000, "utf8_bytes": 1000000},
                               {"depth": 0, "cards": 0, "utf8_bytes": 0}):
                    got = retrieve_reference(graph, query, **limits)
                    record = {"query": query, "limits": limits, "result": got}
                    candidate_cases.append(record)
                    if (got["status"] != "NEEDS_DISAMBIGUATION" or got["ids"]
                        or got["payload_bytes"] != 0
                        or got.get("candidate_target") != candidate["target"]
                        or got.get("candidate_alias") != normalize(alias)):
                        candidate_failures.append(record)
            probe = alias + " __not_an_exact_alias__"
            while normalize(probe) in normalized or normalize(probe) in candidate_normalized:
                probe += "_"
            exact_result = retrieve_reference(graph, probe)
            candidate_exact_cases.append({"query": probe, "result": exact_result})
            collided = copy.deepcopy(graph)
            collided["index"][alias] = candidate["target"]
            collided_result = retrieve_reference(collided, alias)
            candidate_collision_cases.append({"alias": alias, "result": collided_result})
    check("candidate_aliases", "candidate_queries_never_return_confirmed_cards",
          bool(candidate_cases) and not candidate_failures,
          {"cases": candidate_cases, "failures": candidate_failures})
    check("candidate_aliases", "candidate_match_is_normalized_exact_not_substring",
          bool(candidate_exact_cases) and all(x["result"]["status"] == "UNKNOWN" and not x["result"]["ids"]
                                             for x in candidate_exact_cases), candidate_exact_cases)
    check("candidate_aliases", "candidate_precedence_prevents_silent_collision_resolution",
          bool(candidate_collision_cases)
          and all(x["result"]["status"] == "NEEDS_DISAMBIGUATION" and not x["result"]["ids"]
                  for x in candidate_collision_cases),
          {"scope": "in-memory fault injection; input file unchanged", "cases": candidate_collision_cases})
    zeros = {"depth_zero": retrieve_reference(graph, "быстрый старт", depth=0),
             "cards_zero": retrieve_reference(graph, "быстрый старт", cards=0),
             "bytes_zero": retrieve_reference(graph, "быстрый старт", utf8_bytes=0)}
    check("reference_boundaries", "zero_budgets",
          zeros["depth_zero"]["ids"] == ["quickstart"]
          and zeros["cards_zero"]["ids"] == zeros["bytes_zero"]["ids"] == [], zeros)
    root_payload = [{"id": "quickstart", "card": cells["quickstart"]}]
    exact_size = len(canonical_bytes(root_payload))
    below = retrieve_reference(graph, "быстрый старт", utf8_bytes=exact_size - 1)
    exact = retrieve_reference(graph, "быстрый старт", utf8_bytes=exact_size)
    check("reference_boundaries", "utf8_boundary_exact_and_one_byte_short",
          below["ids"] == [] and exact["ids"] == ["quickstart"]
          and exact["payload_bytes"] == exact_size,
          {"root_utf8_bytes": exact_size, "one_byte_short": below, "exact": exact})
    all_boundaries = []
    for cards in range(len(cells) + 1):
        got = retrieve_reference(graph, "быстрый старт", depth=1000, cards=cards, utf8_bytes=1000000)
        if len(got["ids"]) > cards:
            all_boundaries.append(cards)
    check("reference_boundaries", "card_limits_zero_through_graph_size", not all_boundaries,
          {"limits_tested": len(cells) + 1, "failures": all_boundaries})
    invalid_budget_results = []
    for kwargs in ({"depth": -1}, {"cards": -1}, {"utf8_bytes": -1}, {"cards": True}):
        try:
            retrieve_reference(graph, "быстрый старт", **kwargs)
        except ValueError:
            invalid_budget_results.append(True)
        else:
            invalid_budget_results.append(False)
    check("reference_boundaries", "invalid_budget_rejected", all(invalid_budget_results), invalid_budget_results)

    groups = sorted(set(c["group"] for c in checks))
    summary = {"checks_passed": sum(c["status"] == "PASS" for c in checks),
               "checks_total": len(checks),
               "groups_passed": sum(all(c["status"] == "PASS" for c in checks if c["group"] == g) for g in groups),
               "groups_total": len(groups)}
    status = "PASS_OFFLINE_STRUCTURE_AND_REFERENCE_TRAVERSAL" if summary["checks_passed"] == summary["checks_total"] else "FAIL"
    result = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "scope": "Fresh separate local Python process; data validation and newly supplied reference traversal",
        "not_tested": ["semantic relevance of edges", "remote live Human/Semantic Memory", "isolated LLM startup", "automatic loading", "private capsules", "historical JS implementation"],
        "source": {"repository": args.source_repository, "commit": args.source_commit,
                   "path": args.graph.as_posix(), "revision": graph.get("revision"),
                   "version": graph.get("version"), "bytes": len(raw),
                   "sha256": hashlib.sha256(raw).hexdigest(), "git_blob_sha1": blob,
                   "expected_git_blob": args.expected_git_blob,
                   "git_blob_pin_check": "NOT_REQUESTED" if args.expected_git_blob is None else
                                        ("MATCH" if blob == args.expected_git_blob else "MISMATCH")},
        "validator": {"python": platform.python_version(), "implementation": platform.python_implementation(),
                      "sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        "reference_contract": {"order": "BFS, children in stored order, deduplicate when enqueued",
                               "depth_zero": "root only", "zero_cards_or_bytes": "empty",
                               "budget_scope": "canonical UTF-8 JSON array of {id, card}; empty emits 0 card bytes",
                               "byte_overflow": "stop before first overflow, no skip-and-fill",
                               "query_normalization": "Unicode NFC + casefold + collapsed whitespace",
                               "candidate_aliases": "normalized exact match only; NEEDS_DISAMBIGUATION, no cards, explicit candidate target",
                               "candidate_priority": "candidates win over accidental canonical collisions; validation still fails the collision",
                               "status": "explicit new reference semantics; not evidence of an installed runtime"},
        "counts": {"cells": len(cells), "index_aliases": len(index),
                   "edges": sum(len(c["children"]) for c in cells.values()), "anchors": len(anchors),
                   "candidate_aliases": len(candidate_aliases)},
        "provenance_notes": {"conversation_only_source_cells": [k for k, c in cells.items() if c["semantic"]["source"].startswith("current_conversation")],
                             "external_source_anchors_not_fetched_by_validator": sorted(anchors)},
        "summary": summary, "checks": checks}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": status, "summary": summary, "output": str(args.output)}, ensure_ascii=False))
    return 0 if status.startswith("PASS") else 1


if __name__ == "__main__":
    sys.exit(main())
