#!/usr/bin/env python3
"""Publish or update the README game directory through a Discord webhook."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

TABLE_HEADING = "🎮 Play the games"
LINK_RE = re.compile(r"\[([^\]]+)\]\((https://www\.roblox\.com/[^)]+)\)")
VALID_ROBLOX_URL_RE = re.compile(
    r"^https://www\.roblox\.com/(?:join/[^/\s?#]+|games/\d+(?:/[^\s?#]*)?)(?:[/?#].*)?$"
)


def read_games(markdown: str) -> list[tuple[str, str]]:
    lines = markdown.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if TABLE_HEADING in line)
    except StopIteration as exc:
        raise ValueError("README.md has no '🎮 Play the games' section") from exc

    games: list[tuple[str, str]] = []
    for line in lines[start + 1 :]:
        if not line.strip().startswith("|"):
            if games:
                break
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or cells[0].lower() == "game" or all(set(c) <= {"-", ":", " "} for c in cells[0]):
            continue
        if len(cells) < 4:
            continue
        match = LINK_RE.search(cells[-1])
        if match:
            title = cells[0].strip().strip("*")
            games.append((title, match.group(2)))
    if not games:
        raise ValueError("No linked Roblox game rows found in the README table")
    titles = [title.casefold() for title, _ in games]
    urls = [url for _, url in games]
    if any(not title or not VALID_ROBLOX_URL_RE.match(url) for title, url in games):
        raise ValueError("Every game row must have a title and a valid Roblox game or join link")
    if len(titles) != len(set(titles)):
        raise ValueError("Duplicate game titles found in the README table")
    if len(urls) != len(set(urls)):
        raise ValueError("Duplicate Roblox links found in the README table")
    return games


def main() -> int:
    webhook = os.environ.get("DISCORD_ROBLOX_WEBHOOK", "").strip()
    if not webhook.startswith("https://discord.com/api/webhooks/"):
        print("DISCORD_ROBLOX_WEBHOOK is missing or invalid", file=sys.stderr)
        return 2

    message_id = os.environ.get("DISCORD_ROBLOX_MESSAGE_ID", "").strip()
    games = read_games(Path("README.md").read_text(encoding="utf-8-sig"))
    lines = [f"🎮 **Public Roblox games ({len(games)})**", ""]
    lines.extend(f"• [{title}]({url})" for title, url in games)
    lines.extend(("", "Updated automatically from the Roblox-Games README."))
    content = "\n".join(lines)
    if len(content) > 1900:
        raise ValueError(f"Discord post is {len(content)} characters; split the directory into multiple posts")

    endpoint = webhook.rstrip("/")
    if message_id:
        endpoint += f"/messages/{message_id}"
        method = "PATCH"
        result_text = f"Updated the directory with {len(games)} game links"
    else:
        endpoint += "?wait=true"
        method = "POST"
        result_text = f"Posted {len(games)} game links"

    request = urllib.request.Request(
        endpoint,
        data=json.dumps({"content": content, "allowed_mentions": {"parse": []}}, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "RobloxGamesDirectory/1.0"},
        method=method,
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            print(f"Discord accepted: {result_text} (HTTP {response.status}).")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        if exc.code == 404 and message_id:
            print("Saved directory message is missing. Update DISCORD_ROBLOX_MESSAGE_ID to a current message ID.", file=sys.stderr)
        else:
            print(f"Discord webhook failed with HTTP {exc.code}: {detail}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Could not reach Discord: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
