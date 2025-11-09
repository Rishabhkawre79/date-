#!/usr/bin/env python3
"""
Portfolio demo: Developed multiple Python-based applications, showcasing strong
logical problem-solving skills, efficient data processing, and a solid grasp
of automation concepts.

Run:
    python portfolio_demo.py --demo data
    python portfolio_demo.py --demo automation
    python portfolio_demo.py --demo logic
    python portfolio_demo.py --demo all
"""
from __future__ import annotations
import argparse
import csv
import json
import os
import shutil
import time
from datetime import datetime
from typing import List, Dict, Tuple


# ----------------------------
# 1) Data handling demo
# ----------------------------
def create_sample_csv(path: str) -> None:
    rows = [
        {"id": "1", "name": "Alice", "age": "29", "country": "USA"},
        {"id": "2", "name": "Bob", "age": "34", "country": "India"},
        {"id": "3", "name": "Clara", "age": "22", "country": "USA"},
        {"id": "4", "name": "Diego", "age": "27", "country": "Spain"},
        {"id": "5", "name": "Esha", "age": "31", "country": "India"},
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "age", "country"])
        writer.writeheader()
        writer.writerows(rows)


def data_processing_demo() -> None:
    csv_path = "sample_users.csv"
    json_out = "users_summary.json"
    print(f"[data] Creating sample CSV at {csv_path}")
    create_sample_csv(csv_path)

    print("[data] Reading CSV and computing summaries...")
    users: List[Dict[str, str]] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            # transform types
            r["age"] = int(r["age"])
            users.append(r)

    # compute average age
    avg_age = sum(u["age"] for u in users) / len(users)
    # group by country
    by_country: Dict[str, List[Dict[str, str]]] = {}
    for u in users:
        by_country.setdefault(u["country"], []).append(u)

    summary = {
        "num_users": len(users),
        "average_age": round(avg_age, 2),
        "countries": {c: len(lst) for c, lst in by_country.items()},
        "generated_at": datetime.utcnow().isoformat() + "Z",
    }

    print(f"[data] Summary: {summary}")
    print(f"[data] Writing JSON summary to {json_out}")
    with open(json_out, "w", encoding="utf-8") as f:
        json.dump({"users": users, "summary": summary}, f, indent=2)

    print("[data] Done. (CSV and JSON files created.)")


# ----------------------------
# 2) Automation demo
# ----------------------------
def automation_demo() -> None:
    workdir = "automation_workspace"
    os.makedirs(workdir, exist_ok=True)
    print(f"[automation] Workspace: {workdir}")

    # Step 1: create timestamped files as if an automation produced them
    for i in range(1, 4):
        fname = os.path.join(workdir, f"report_{i}.txt")
        with open(fname, "w", encoding="utf-8") as f:
            f.write(f"Report {i}\nGenerated: {datetime.utcnow().isoformat()}Z\n")
        time.sleep(0.1)  # tiny pause to vary timestamps
    print("[automation] Created sample report files.")

    # Step 2: move processed files into a dated folder and rename
    processed_dir = os.path.join(workdir, "processed_" + datetime.utcnow().strftime("%Y%m%d"))
    os.makedirs(processed_dir, exist_ok=True)
    for fname in os.listdir(workdir):
        full = os.path.join(workdir, fname)
        if os.path.isfile(full) and fname.startswith("report_"):
            new_name = f"PROCESSED_{fname}"
            dest = os.path.join(processed_dir, new_name)
            shutil.move(full, dest)
            print(f"[automation] Moved {fname} -> {dest}")

    # Step 3: simulate a notification (no external network calls)
    # In a real automation you'd call an API or send an email; here we print a message.
    print(f"[automation] Processing complete. {len(os.listdir(processed_dir))} files in {processed_dir}")
    print("[automation] (Simulated) Notification: Automation pipeline finished successfully.")


# ----------------------------
# 3) Logic / algorithmic demo
#    Subset-sum example: find one subset that sums to target (classic DP + backtrack)
# ----------------------------
def subset_sum_exists(nums: List[int], target: int) -> Tuple[bool, List[int]]:
    """
    Return (exists, subset) where subset is one list of numbers summing to target if exists.
    Uses dynamic programming to compute possibility, then backtracks to extract one solution.
    """
    n = len(nums)
    # dp[i][s] whether sum s achievable using first i items (0..n)
    # We'll compress dp to list of sets for memory clarity.
    possible: List[set] = [set() for _ in range(n + 1)]
    possible[0].add(0)
    for i in range(1, n + 1):
        a = nums[i - 1]
        possible[i] = set(possible[i - 1])  # copy previous possibilities
        for s in possible[i - 1]:
            possible[i].add(s + a)

    if target not in possible[n]:
        return False, []

    # backtrack to find the subset
    res: List[int] = []
    i = n
    s = target
    while i > 0 and s != 0:
        # if s achievable without nums[i-1], it wasn't used
        if s in possible[i - 1]:
            i -= 1
            continue
        else:
            # must have used nums[i-1]
            res.append(nums[i - 1])
            s -= nums[i - 1]
            i -= 1

    return True, list(reversed(res))


def logic_demo() -> None:
    nums = [3, 34, 4, 12, 5, 2]
    target = 9
    print(f"[logic] Given nums={nums}, target={target}")
    exists, subset = subset_sum_exists(nums, target)
    if exists:
        print(f"[logic] Subset found that sums to {target}: {subset}")
    else:
        print(f"[logic] No subset sums to {target}.")


# ----------------------------
# CLI and runner
# ----------------------------
def run_all() -> None:
    print("=== Running all demos ===")
    data_processing_demo()
    print()
    automation_demo()
    print()
    logic_demo()
    print("=== All demos finished ===")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Portfolio demo script")
    parser.add_argument(
        "--demo",
        choices=["data", "automation", "logic", "all"],
        default="all",
        help="Which demo to run",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.demo == "data":
        data_processing_demo()
    elif args.demo == "automation":
        automation_demo()
    elif args.demo == "logic":
        logic_demo()
    else:
        run_all()


if __name__ == "__main__":
    main()
