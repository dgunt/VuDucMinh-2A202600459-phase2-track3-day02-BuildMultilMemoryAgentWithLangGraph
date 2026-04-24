import json
from pathlib import Path
from unittest import case

from agent_no_memory import run_agent as run_no_memory
from agent_with_memory import run_agent as run_with_memory, reset_memory


ROOT = Path(__file__).resolve().parents[1]
CASES_PATH = ROOT / "benchmark" / "cases.json"
OUTPUT_PATH = ROOT / "outputs" / "BENCHMARK.md"


def is_pass(response: str, expected_keyword: str) -> bool:
    return expected_keyword.lower() in response.lower()


def run_conversation(agent_func, turns):
    final_response = ""

    for turn in turns:
        final_response = agent_func(turn)

    return final_response


def estimate_tokens(text: str) -> int:
    # Rough estimate: 1 token ≈ 4 chars
    return max(1, len(text) // 4)


def main():
    cases = json.loads(CASES_PATH.read_text(encoding="utf-8"))

    rows = []
    passed = 0

    for case in cases:
        print(f"Running case {case['id']}: {case['scenario']}")

        no_memory_result = run_conversation(run_no_memory, case["turns"])
        with_memory_result = run_conversation(run_with_memory, case["turns"])

        ok = is_pass(with_memory_result, case["expected_keyword"])
        if ok:
            passed += 1

        rows.append({
            "id": case["id"],
            "scenario": case["scenario"],
            "no_memory": no_memory_result.replace("\n", " "),
            "with_memory": with_memory_result.replace("\n", " "),
            "expected": case["expected_keyword"],
            "pass": "Pass" if ok else "Fail",
            "tokens_no_memory": estimate_tokens(no_memory_result),
            "tokens_with_memory": estimate_tokens(with_memory_result)
        })

        reset_memory()
        with_memory_result = run_conversation(run_with_memory, case["turns"])

    write_report(rows, passed, len(cases))


def write_report(rows, passed, total):
    lines = []

    lines.append("# BENCHMARK.md")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Total cases: {total}")
    lines.append(f"- Passed: {passed}/{total}")
    lines.append(f"- Memory hit rate estimate: {passed / total:.2f}")
    lines.append("")
    lines.append("## Benchmark Table")
    lines.append("")
    lines.append("| # | Scenario | Expected | No-memory result | With-memory result | Pass |")
    lines.append("|---|----------|----------|------------------|--------------------|------|")

    for r in rows:
        lines.append(
            f"| {r['id']} | {r['scenario']} | {r['expected']} | "
            f"{r['no_memory'][:80]} | {r['with_memory'][:80]} | {r['pass']} |"
        )

    lines.append("")
    lines.append("## Token Budget Estimate")
    lines.append("")
    lines.append("| # | No-memory tokens | With-memory tokens |")
    lines.append("|---|------------------|--------------------|")

    for r in rows:
        lines.append(
            f"| {r['id']} | {r['tokens_no_memory']} | {r['tokens_with_memory']} |"
        )

    lines.append("")
    lines.append("## Reflection")
    lines.append("")
    lines.append("- Long-term memory is the most privacy-sensitive because it may store user profile facts such as name, preference, allergy, or goals.")
    lines.append("- Semantic retrieval can fail if keyword matching retrieves irrelevant documents.")
    lines.append("- The current router is rule-based, so it will not scale well to complex natural language.")
    lines.append("- The current solution does not implement TTL or user-controlled deletion yet.")
    lines.append("- If the user asks to delete memory, the system should clear short-term buffer, long-term profile, episodic logs, and semantic store entries related to that user.")

    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved report to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()