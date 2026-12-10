"""CLI:  triage run <tickets.json>   |   triage graph  (prints a Mermaid diagram)"""

import argparse
import json

from triage.graph import build_graph


def main() -> None:
    parser = argparse.ArgumentParser(prog="triage")
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run", help="triage tickets from a JSON file")
    run.add_argument("file")
    sub.add_parser("graph", help="print the graph as Mermaid")
    args = parser.parse_args()

    app = build_graph()
    if args.cmd == "graph":
        print(app.get_graph().draw_mermaid())
        return

    with open(args.file) as f:
        tickets = json.load(f)
    for t in tickets:
        out = app.invoke(t)
        print(
            f"[{t['ticket_id']}] {out.get('category')}/{out.get('urgency')} -> {out['resolution']}"
        )
        if out["resolution"] == "escalated":
            print(f"    summary: {out.get('escalation_summary', '')[:200]}")


if __name__ == "__main__":
    main()
