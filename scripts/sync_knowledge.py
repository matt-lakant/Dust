#!/usr/bin/env python3
"""Push a folder of Markdown pages to one Dust folder (by default knowledge/ to "Support KB").

The repo is the source of truth:
- every *.md file of KNOWLEDGE_DIR (except README.md) is upserted as one Dust document;
- a document in the Dust folder with no matching file here is deleted.

Document IDs follow the IDs Dust gave the pages when they were first uploaded by hand
("1-data-delivery-schedule.md" -> "1_data_delivery_schedule_md"), so the first run
replaces those pages instead of adding copies.

Environment (set by .github/workflows/sync-knowledge.yml):
  DUST_API_KEY        repo secret, never printed
  DUST_WORKSPACE_ID   repo variable (scdFwGV42H)
  DUST_API_HOST       https://eu.dust.tt for the EU region
  DUST_SPACE_ID       space holding the folder (Company Data)
  DUST_DATA_SOURCE_ID the folder's data source sId
  KNOWLEDGE_DIR       repo folder to push, relative to the repo root (default knowledge)
  DRY_RUN             "true" to print the plan without changing Dust
"""
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = REPO_ROOT / (os.environ.get("KNOWLEDGE_DIR", "").strip() or "knowledge")


def env(name):
    value = os.environ.get(name, "").strip()
    if not value:
        sys.exit(f"Missing environment variable {name}")
    return value


API_KEY = env("DUST_API_KEY")
BASE = (
    f"{env('DUST_API_HOST').rstrip('/')}/api/v1/w/{env('DUST_WORKSPACE_ID')}"
    f"/spaces/{env('DUST_SPACE_ID')}/data_sources/{env('DUST_DATA_SOURCE_ID')}/documents"
)
DRY_RUN = os.environ.get("DRY_RUN", "false").lower() == "true"


def call(method, url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {API_KEY}")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as err:
        detail = err.read().decode(errors="replace")[:500]
        sys.exit(f"{method} {url.replace(BASE, '<folder>')} failed: HTTP {err.code} {detail}")


def document_id(filename):
    # Same rule Dust applied on manual upload: every non-alphanumeric character becomes "_".
    return re.sub(r"[^A-Za-z0-9]", "_", filename)


def main():
    files = sorted(p for p in KNOWLEDGE_DIR.glob("*.md") if p.name.lower() != "readme.md")
    if not files:
        # Guard: an empty folder would delete the whole KB in Dust.
        sys.exit(f"{KNOWLEDGE_DIR.name}/ holds no page: refusing to sync (it would empty the Dust folder).")

    wanted = {document_id(p.name): p for p in files}

    existing = call("GET", BASE).get("documents", [])
    existing_ids = {d["document_id"] for d in existing}

    for doc_id, path in wanted.items():
        action = "update" if doc_id in existing_ids else "create"
        print(f"{action}: {path.name} -> {doc_id}")
        if not DRY_RUN:
            call(
                "POST",
                f"{BASE}/{doc_id}",
                {"title": path.name, "mime_type": "text/markdown", "text": path.read_text(encoding="utf-8")},
            )

    for doc_id in sorted(existing_ids - wanted.keys()):
        print(f"delete: {doc_id} (no file in {KNOWLEDGE_DIR.name}/)")
        if not DRY_RUN:
            call("DELETE", f"{BASE}/{doc_id}")

    print("Dry run: Dust unchanged." if DRY_RUN else f"The Dust folder now matches {KNOWLEDGE_DIR.name}/.")


if __name__ == "__main__":
    main()
