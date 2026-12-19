#!/usr/bin/env python3
"""Deterministic legislative seat allocator and coalition checker for Polis.

Python 3.10+ standard library only.
Supports: pr_dhondt, pr_sainte_lague, fptp, mmp, irv_rcv, two_round.
Guarantees exact seat conservation (sum(seats) == total_seats).
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any


def allocate_highest_averages(
    votes: dict[str, float],
    total_seats: int,
    divisors: str = "dhondt",
    threshold_pct: float = 0.0,
) -> dict[str, int]:
    total_vote = sum(v for v in votes.values() if v > 0)
    if total_vote <= 0:
        raise ValueError("Vote shares must sum to > 0")

    eligible = {
        party: v
        for party, v in votes.items()
        if v > 0 and (v / total_vote) * 100.0 >= threshold_pct
    }
    if not eligible:
        raise ValueError(f"No party cleared the {threshold_pct}% electoral threshold")

    seats = {party: 0 for party in votes}
    for _ in range(total_seats):
        best_party = None
        best_quotient = -1.0
        for party in sorted(eligible):
            s = seats[party]
            denom = (s + 1) if divisors == "dhondt" else (2 * s + 1)
            quotient = eligible[party] / denom
            if quotient > best_quotient:
                best_quotient = quotient
                best_party = party
        assert best_party is not None
        seats[best_party] += 1
    return seats


def allocate_fptp(
    votes: dict[str, float],
    total_seats: int,
    exponent: float = 2.6,
    regional_overrides: dict[str, int] | None = None,
) -> dict[str, int]:
    """Calibrated generalized cube-law FPTP allocator with optional regional seat locks."""
    overrides = regional_overrides or {}
    seats = {party: 0 for party in votes}
    locked_total = 0
    for party, count in overrides.items():
        if count < 0:
            raise ValueError(f"Negative regional override for {party!r}")
        seats[party] = int(count)
        locked_total += int(count)

    if locked_total > total_seats:
        raise ValueError(f"Regional overrides ({locked_total}) exceed total_seats ({total_seats})")

    remaining_seats = total_seats - locked_total
    pool = {p: max(0.0, float(v)) for p, v in votes.items() if p not in overrides and v > 0}
    if remaining_seats > 0:
        if not pool:
            raise ValueError("No non-overridden parties available for remaining FPTP seats")
        weighted = {p: (v ** exponent) for p, v in pool.items()}
        alloc = allocate_highest_averages(weighted, remaining_seats, divisors="dhondt", threshold_pct=0.0)
        for party, count in alloc.items():
            seats[party] = seats.get(party, 0) + count
    return seats


def allocate_mmp(
    votes: dict[str, float],
    total_seats: int,
    threshold_pct: float = 5.0,
) -> dict[str, int]:
    """Mixed-member proportional: overall seats follow Sainte-Laguë above threshold."""
    return allocate_highest_averages(votes, total_seats, divisors="sainte_lague", threshold_pct=threshold_pct)


def allocate_two_round_or_irv(
    votes: dict[str, float],
    total_seats: int,
    exponent: float = 1.9,
    regional_overrides: dict[str, int] | None = None,
) -> dict[str, int]:
    """Single-member runoff / IRV gives softer majoritarian bonus than pure FPTP."""
    return allocate_fptp(votes, total_seats, exponent=exponent, regional_overrides=regional_overrides)


def summarize_result(system: str, total_seats: int, seats: dict[str, int]) -> dict[str, Any]:
    majority = (total_seats // 2) + 1
    ordered = sorted(seats.items(), key=lambda kv: (-kv[1], kv[0]))
    top_party, top_seats = ordered[0]
    has_majority = top_seats >= majority

    two_party_coalitions: list[dict[str, Any]] = []
    if not has_majority:
        non_zero = [(p, s) for p, s in ordered if s > 0]
        for i in range(len(non_zero)):
            for j in range(i + 1, len(non_zero)):
                combined = non_zero[i][1] + non_zero[j][1]
                if combined >= majority:
                    two_party_coalitions.append(
                        {"parties": [non_zero[i][0], non_zero[j][0]], "seats": combined}
                    )

    return {
        "electoral_system": system,
        "total_seats": total_seats,
        "total_allocated": sum(seats.values()),
        "majority_threshold": majority,
        "seats_by_party": seats,
        "largest_party": top_party,
        "largest_party_seats": top_seats,
        "single_party_majority": has_majority,
        "viable_two_party_coalitions": two_party_coalitions[:6],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deterministic legislative seat allocator for Polis.")
    parser.add_argument(
        "--system",
        required=True,
        choices=["pr_dhondt", "pr_sainte_lague", "fptp", "mmp", "irv_rcv", "two_round"],
    )
    parser.add_argument("--seats", type=int, required=True, help="Total legislative seats (> 0).")
    parser.add_argument("--votes", required=True, help='JSON object of party vote shares, e.g. \'{"A": 40, "B": 35}\'.')
    parser.add_argument("--threshold", type=float, default=0.0, help="Legal percentage threshold for PR/MMP (default 0.0).")
    parser.add_argument("--regional", help='Optional JSON object of locked regional seats for FPTP/IRV/two-round.')
    parser.add_argument("--json", action="store_true", help="Output structured JSON.")
    args = parser.parse_args(argv)

    if args.seats <= 0:
        print("ERROR: --seats must be > 0", file=sys.stderr)
        return 1
    try:
        votes = {str(k): float(v) for k, v in json.loads(args.votes).items()}
        regional = {str(k): int(v) for k, v in json.loads(args.regional).items()} if args.regional else None
        if args.system == "pr_dhondt":
            seats = allocate_highest_averages(votes, args.seats, "dhondt", args.threshold)
        elif args.system == "pr_sainte_lague":
            seats = allocate_highest_averages(votes, args.seats, "sainte_lague", args.threshold)
        elif args.system == "mmp":
            seats = allocate_mmp(votes, args.seats, args.threshold)
        elif args.system == "fptp":
            seats = allocate_fptp(votes, args.seats, regional_overrides=regional)
        else:
            seats = allocate_two_round_or_irv(votes, args.seats, regional_overrides=regional)
        result = summarize_result(args.system, args.seats, seats)
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(
            f"System: {result['electoral_system']} | Seats: {result['total_allocated']}/{result['total_seats']} "
            f"| Majority: {result['majority_threshold']}"
        )
        for party, count in sorted(result["seats_by_party"].items(), key=lambda kv: (-kv[1], kv[0])):
            print(f"  {party}: {count}")
        if result["single_party_majority"]:
            print(f"Outcome: Single-party majority for {result['largest_party']}")
        else:
            print("Outcome: Hung parliament (coalition or minority government required)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
