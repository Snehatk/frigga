#!/usr/bin/env python3
"""Sync test execution counts from Test_Cases.xlsx into Scenario_Coverage.xlsx."""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import openpyxl


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync execution statuses from test-management/Test_Cases.xlsx into Scenario_Coverage.xlsx."
    )
    parser.parse_args()

    root = project_root()
    tc_path = root / "test-management" / "Test_Cases.xlsx"
    cov_path = root / "test-management" / "Scenario_Coverage.xlsx"

    if not tc_path.is_file() or not cov_path.is_file():
        print("ERROR: Missing Test_Cases.xlsx or Scenario_Coverage.xlsx in test-management/.", file=sys.stderr)
        return 1

    wb_tc = openpyxl.load_workbook(tc_path, data_only=True)
    ws_tc = wb_tc["Test_Cases"]

    headers = [ws_tc.cell(row=1, column=c).value for c in range(1, ws_tc.max_column + 1)]
    col_idx = {h: i + 1 for i, h in enumerate(headers) if h}

    status_by_id: dict[str, str] = {}
    mod_stats: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    overall = defaultdict(int)

    for r in range(2, ws_tc.max_row + 1):
        tc_id = ws_tc.cell(row=r, column=col_idx["Test Case ID"]).value
        if not tc_id:
            continue
        tc_id = str(tc_id).strip()
        module = str(ws_tc.cell(row=r, column=col_idx["Module"]).value or "Unknown").strip()
        status = str(ws_tc.cell(row=r, column=col_idx["Status"]).value or "Not Executed").strip()
        status_by_id[tc_id] = status
        mod_stats[module]["Total"] += 1
        mod_stats[module][status] += 1
        overall["Total"] += 1
        overall[status] += 1

    wb_cov = openpyxl.load_workbook(cov_path)
    ws_cov = wb_cov["Coverage_Matrix"]
    cov_headers = [ws_cov.cell(row=1, column=c).value for c in range(1, ws_cov.max_column + 1)]
    c_idx = {h: i + 1 for i, h in enumerate(cov_headers) if h}

    for r in range(2, ws_cov.max_row + 1):
        mod_val = ws_cov.cell(row=r, column=c_idx["Feature/Module"]).value
        if not mod_val or str(mod_val).strip().upper() == "TOTAL":
            continue
        ids_raw = str(ws_cov.cell(row=r, column=c_idx["Test Case IDs"]).value or "")
        tc_ids = [x.strip() for x in ids_raw.split(",") if x.strip()]
        passed = sum(1 for tid in tc_ids if status_by_id.get(tid) == "Pass")
        failed = sum(1 for tid in tc_ids if status_by_id.get(tid) == "Fail")
        blocked = sum(1 for tid in tc_ids if status_by_id.get(tid) == "Blocked")

        ws_cov.cell(row=r, column=c_idx["Total"], value=len(tc_ids))
        ws_cov.cell(row=r, column=c_idx["Passed"], value=passed)
        ws_cov.cell(row=r, column=c_idx["Failed"], value=failed)
        ws_cov.cell(row=r, column=c_idx["Blocked"], value=blocked)

    wb_cov.save(cov_path)

    total = overall["Total"]
    passed = overall["Pass"]
    failed = overall["Fail"]
    blocked = overall["Blocked"]
    executed = passed + failed + blocked
    not_exec = overall["Not Executed"]
    exec_pct = (executed / total * 100.0) if total else 0.0
    pass_rate = (passed / executed * 100.0) if executed else 0.0

    print("Synced Scenario_Coverage.xlsx from Test_Cases.xlsx.")
    print("")
    print(f"Overall: Total={total}, Executed={executed} ({exec_pct:.1f}%), Pass={passed}, Fail={failed}, Blocked={blocked}, Not Executed={not_exec}, Pass Rate={pass_rate:.1f}%")
    print("")
    print("| Module | Total | Executed | Pass | Fail | Blocked | Not Executed |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for mod, st in mod_stats.items():
        m_tot = st["Total"]
        m_p = st["Pass"]
        m_f = st["Fail"]
        m_b = st["Blocked"]
        m_ex = m_p + m_f + m_b
        m_ne = st["Not Executed"]
        print(f"| {mod} | {m_tot} | {m_ex} | {m_p} | {m_f} | {m_b} | {m_ne} |")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
