"""Recompute the comparability verdict from the typed cards.

This reads cards.json, compares the two results on a fixed list of dimensions,
and prints the verdict with its named reasons. It is fully deterministic. There
is no language model, no network, and no hidden state. The only dependency is
the Python standard library, so anyone can rerun it and get the same answer.

Run from this folder:  python compare.py
It also writes verdict.json next to cards.json.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE / "cards.json"

# The dimensions that must line up before two results can be placed in direct
# contradiction. If any one of them differs, the results are not comparable.
LOAD_BEARING = [
    "observable_class",
    "mediator_status",
    "system_class",
    "region_scope",
    "evidence_and_variable",
]


def classify(dim, a, b):
    """Return (status, detail) for one dimension. status is match, mismatch or unstated."""
    if dim == "observable_class":
        if a["observable_class"] == b["observable_class"]:
            return "match", "same observable class"
        if a.get("bridge_stated") or b.get("bridge_stated"):
            return "match", "different classes but a stated measured bridge exists"
        return "mismatch", (
            f"{a['observable_class']} vs {b['observable_class']}, no stated measured bridge")
    if dim == "mediator_status":
        if a["mediator_status"] == "unstated" or b["mediator_status"] == "unstated":
            return "unstated", (
                f"{a['mediator_status']} vs {b['mediator_status']}: a mediator status is unstated, "
                "so comparability cannot be confirmed on this dimension")
        if a["mediator_status"] == b["mediator_status"]:
            return "match", "same mediator status"
        return "mismatch", f"{a['mediator_status']} vs {b['mediator_status']}"
    if dim == "system_class":
        if a["system_class"] == b["system_class"]:
            return "match", "same system class"
        return "mismatch", f"{a['system_class']} vs {b['system_class']}"
    if dim == "region_scope":
        if a["region_scope"] == b["region_scope"]:
            return "match", "same region scope"
        return "mismatch", f"{a['region_scope']} vs {b['region_scope']}"
    if dim == "evidence_and_variable":
        same_ev = a["evidence_type"] == b["evidence_type"]
        same_var = a["manipulated_variable"] == b["manipulated_variable"]
        if same_ev and same_var:
            return "match", "same evidence type and manipulated variable"
        bits = []
        if not same_ev:
            bits.append(f"evidence type {a['evidence_type']} vs {b['evidence_type']}")
        if not same_var:
            bits.append(f"manipulated variable {a['manipulated_variable']} vs {b['manipulated_variable']}")
        return "mismatch", "; ".join(bits)
    raise ValueError(dim)


def main():
    data = json.loads(CARDS.read_text())
    ci = data["comparison_inputs"]
    a, b = ci["IGSR"], ci["CW2019"]

    dims = {}
    for dim in LOAD_BEARING:
        status, detail = classify(dim, a, b)
        dims[dim] = {"status": status, "detail": detail}

    directions_opposite = a["relation_direction"] != b["relation_direction"]
    mismatched = [d for d, v in dims.items() if v["status"] == "mismatch"]
    unstated = [d for d, v in dims.items() if v["status"] == "unstated"]

    if mismatched:
        verdict = "NOT COMPARABLE"
    elif unstated:
        verdict = "UNCONFIRMED"
    elif directions_opposite:
        verdict = "FORK"
    else:
        verdict = "NOT COMPARABLE"  # comparable but same direction: no contradiction

    result = {
        "verdict": verdict,
        "relation_directions": {
            "IGSR": a["relation_direction"],
            "CW2019": b["relation_direction"],
            "opposite": directions_opposite,
        },
        "dimensions": dims,
        "mismatched_dimensions": mismatched,
        "unstated_dimensions": unstated,
    }
    (HERE / "verdict.json").write_text(json.dumps(result, indent=2) + "\n")

    print("verdict:", verdict)
    print("relation directions: IGSR =", a["relation_direction"],
          "| CW2019 =", b["relation_direction"], "| opposite:", directions_opposite)
    print("")
    print("dimensions:")
    for dim in LOAD_BEARING:
        v = dims[dim]
        print(f"  {dim}: {v['status']} ({v['detail']})")
    print("")
    if mismatched:
        print("mismatched load-bearing dimensions (the named reasons):", ", ".join(mismatched))
    if unstated:
        print("unstated load-bearing dimensions (cannot confirm comparability):", ", ".join(unstated))
    if verdict == "NOT COMPARABLE":
        print("")
        print("Reading: the two results cannot be placed in direct contradiction.")
        print("The surface disagreement dissolves into the named reasons above.")
        print("Nothing here says either paper is wrong.")


if __name__ == "__main__":
    main()
