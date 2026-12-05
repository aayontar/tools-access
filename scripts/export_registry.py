#!/usr/bin/env python3
# © 2026 Ahmet Alper Yontar. Export all access requests to registry.csv (needs gh, logged in).
"""Columns: issue, date, github, name, institution, position, country, tools, purpose, orcid, status."""
import csv
import json
import re
import subprocess
import sys

R = sys.argv[1] if len(sys.argv) > 1 else "aayontar/tools-access"
raw = subprocess.check_output(["gh", "issue", "list", "--repo", R, "--label", "access-request", "--state", "all",
                               "--limit", "5000", "--json", "number,createdAt,author,body,labels"], text=True)


def field(body, label):
    m = re.search(r"### " + re.escape(label) + r"\s*\n\s*\n(.*?)(?=\n### |\Z)", body, re.S)
    v = m.group(1).strip() if m else ""
    return "" if v == "_No response_" else v


rows = []
for it in json.loads(raw):
    b = it["body"] or ""
    tools = [t for t in ("GTeA", "Agent Simit", "SUSAM", "KOR", "TUNGA") if re.search(r"- \[[xX]\] " + t + r" \(", b)]
    labels = {x["name"] for x in it["labels"]}
    rows.append({"issue": it["number"], "date": it["createdAt"][:10], "github": it["author"]["login"],
                 "name": field(b, "Full name"), "institution": field(b, "Institution"), "position": field(b, "Position"),
                 "country": field(b, "Country"), "tools": "; ".join(tools), "purpose": field(b, "Intended use"),
                 "orcid": field(b, "ORCID (optional)"),
                 "status": "granted" if "granted" in labels else ("needs-info" if "needs-info" in labels else "pending")})
with open("registry.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["issue"])
    w.writeheader()
    w.writerows(rows)
print(f"{len(rows)} requests -> registry.csv")
