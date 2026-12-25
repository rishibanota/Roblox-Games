#!/usr/bin/env python3
"""Send newly opened GitHub bug reports and suggestions to Discord."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


def main() -> int:
    payload_path = os.environ.get("GITHUB_EVENT_PATH", "")
    if not payload_path:
        print("GITHUB_EVENT_PATH is missing", file=sys.stderr)
        return 2
    event = json.loads(Path(payload_path).read_text(encoding="utf-8"))
    issue = event.get("issue", {})
    labels = {label.get("name", "").casefold() for label in issue.get("labels", [])}
    if "bug" in labels:
        webhook = os.environ.get("DISCORD_BUG_REPORTS_WEBHOOK", "").strip()
        kind = "New bug report"
    elif "enhancement" in labels:
        webhook = os.environ.get("DISCORD_SUGGESTIONS_WEBHOOK", "").strip()
        kind = "New game suggestion"
    else:
        print("Issue has no bug or enhancement label; nothing to post.")
        return 0

    if not webhook.startswith("https://discord.com/api/webhooks/"):
        print(f"Discord webhook for {kind} is missing or invalid", file=sys.stderr)
        return 2

    number = issue.get("number", "?")
    title = " ".join(str(issue.get("title", "Untitled issue")).split())
    url = issue.get("html_url", "")
    if not url.startswith("https://github.com/rishibanota/Roblox-Games/issues/"):
        print("Issue URL is missing or outside the expected repository", file=sys.stderr)
        return 2
    content = f"{kind}: [#{number} - {title}]({url})"
    body = json.dumps({"content": content, "allowed_mentions": {"parse": []}}).encode("utf-8")
    request = urllib.request.Request(
        webhook,
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": "RobloxGamesIssueNotifier/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            print(f"Discord accepted the {kind} notification (HTTP {response.status}).")
    except urllib.error.HTTPError as exc:
        print(f"Discord webhook failed with HTTP {exc.code}.", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Could not reach Discord: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
