#!/usr/bin/env python3
"""Deterministic fiscal balance, debt-trajectory, and stress calculator for Polis.

Python 3.10+ standard library only. Reads a Polis country JSON file and
optionally simulates proposed revenue, expenditure, or interest-rate deltas.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def evaluate_fiscal(
    econ: dict[str, Any],
    revenue_delta: float = 0.0,
    expenditure_delta: float = 0.0,
    rate_delta: float = 0.0,
) -> dict[str, Any]:
    gdp = float(econ["gdp_usd_billions"])
    if gdp <= 0:
        raise ValueError("gdp_usd_billions must be > 0")

    growth_pct = float(econ.get("gdp_growth_pct", 1.5))
    inflation_pct = float(econ.get("inflation_pct", 2.0))
    unemployment_pct = float(econ.get("unemployment_pct", 5.0))
    rate_pct = float(econ.get("policy_interest_rate_pct", 4.0)) + rate_delta
    revenue = max(0.0, float(econ["budget_revenue_billions"]) + revenue_delta)
    expenditure = max(0.0, float(econ["budget_expenditure_billions"]) + expenditure_delta)
    debt_pct = max(0.0, float(econ["debt_to_gdp_pct"]))

    fiscal_balance = revenue - expenditure
    deficit_pct_gdp = (-fiscal_balance / gdp) * 100.0
    real_rate_pct = rate_pct - inflation_pct

    # Standard debt dynamics: d_t+1 = d_t * (1 + r_eff)/(1 + g_nom) + primary_deficit_pct
    # Approximate effective average interest rate on sovereign stock as 0.7 * policy_rate + 1.0% term spread
    eff_nominal_rate = max(0.0, 0.7 * rate_pct + 1.0) / 100.0
    nominal_growth = (growth_pct + inflation_pct) / 100.0
    # Estimate current interest burden already inside expenditure (~ debt * eff_nominal_rate)
    est_interest_pct_gdp = debt_pct * eff_nominal_rate
    primary_deficit_pct = deficit_pct_gdp - est_interest_pct_gdp

    denom = max(0.5, 1.0 + nominal_growth)
    projected_debt_1y = max(0.0, debt_pct * ((1.0 + eff_nominal_rate) / denom) + primary_deficit_pct)
    debt_delta_1y = projected_debt_1y - debt_pct

    # Fiscal impulse & simple macroeconomic pressure estimates
    impulse_pct_gdp = ((expenditure_delta - revenue_delta) / gdp) * 100.0
    est_cpi_pressure = round(max(-1.5, min(4.0, 0.25 * impulse_pct_gdp - 0.35 * rate_delta)), 2)
    est_growth_impact = round(max(-3.0, min(3.0, 0.45 * impulse_pct_gdp - 0.30 * rate_delta)), 2)
    misery_index = round(inflation_pct + unemployment_pct, 2)

    if (deficit_pct_gdp > 8.0 and debt_pct > 110.0) or inflation_pct > 12.0 or projected_debt_1y > 140.0:
        stress = "critical"
    elif (deficit_pct_gdp > 5.5 and debt_pct > 95.0) or debt_delta_1y > 4.5 or (real_rate_pct > growth_pct + 2.5 and debt_pct > 85.0):
        stress = "elevated"
    elif deficit_pct_gdp > 3.0 or debt_pct > 65.0 or inflation_pct > 4.5:
        stress = "moderate"
    else:
        stress = "low"

    warnings: list[str] = []
    if deficit_pct_gdp > 5.0 and debt_pct > 90.0:
        warnings.append("High deficit on top of elevated debt stock: bond yield repricing risk.")
    if impulse_pct_gdp > 2.0 and inflation_pct > 3.5:
        warnings.append("Pro-cyclical fiscal stimulus while inflation is above target: likely central bank tightening.")
    if rate_pct < inflation_pct - 2.0 and inflation_pct > 5.0:
        warnings.append("Deeply negative real interest rate during high inflation: currency depreciation risk.")

    return {
        "gdp_usd_billions": round(gdp, 2),
        "revenue_billions": round(revenue, 2),
        "expenditure_billions": round(expenditure, 2),
        "fiscal_balance_billions": round(fiscal_balance, 2),
        "deficit_pct_gdp": round(deficit_pct_gdp, 2),
        "policy_interest_rate_pct": round(rate_pct, 2),
        "real_interest_rate_pct": round(real_rate_pct, 2),
        "current_debt_to_gdp_pct": round(debt_pct, 2),
        "projected_debt_to_gdp_1y": round(projected_debt_1y, 2),
        "debt_delta_1y_pts": round(debt_delta_1y, 2),
        "fiscal_impulse_pct_gdp": round(impulse_pct_gdp, 2),
        "est_cpi_pressure_pts": est_cpi_pressure,
        "est_growth_impact_pts": est_growth_impact,
        "misery_index": misery_index,
        "fiscal_stress_level": stress,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Evaluate national fiscal balance and 1-year debt trajectory.")
    parser.add_argument("country_json", type=Path, help="Path to simulation/countries/<id>.json.")
    parser.add_argument("--revenue-delta", type=float, default=0.0, help="Proposed revenue change in USD billions.")
    parser.add_argument("--expenditure-delta", type=float, default=0.0, help="Proposed spending change in USD billions.")
    parser.add_argument("--rate-delta", type=float, default=0.0, help="Proposed policy interest-rate change in percentage points.")
    parser.add_argument("--json", action="store_true", help="Output structured JSON.")
    args = parser.parse_args(argv)

    if not args.country_json.is_file():
        print(f"ERROR: Country JSON not found: {args.country_json}", file=sys.stderr)
        return 2
    try:
        country = json.loads(args.country_json.read_text(encoding="utf-8"))
        econ = country.get("economy")
        if not isinstance(econ, dict):
            raise ValueError("Missing 'economy' object in country JSON")
        result = evaluate_fiscal(econ, args.revenue_delta, args.expenditure_delta, args.rate_delta)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"country_id": country.get("id"), **result}, indent=2))
    else:
        print(
            f"{country.get('name', country.get('id'))} | Deficit: {result['deficit_pct_gdp']}% GDP "
            f"| Debt: {result['current_debt_to_gdp_pct']}% -> {result['projected_debt_to_gdp_1y']}% (1Y) "
            f"| Real rate: {result['real_interest_rate_pct']}% | Stress: {result['fiscal_stress_level'].upper()}"
        )
        for warn in result["warnings"]:
            print(f"  WARNING: {warn}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
