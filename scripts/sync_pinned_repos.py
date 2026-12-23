#!/usr/bin/env python3
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.request

GRAPHQL_ENDPOINT = "https://api.github.com/graphql"
PINNED_REPOS_QUERY = """
query($login: String!) {
  user(login: $login) {
    pinnedItems(first: 6, types: [REPOSITORY]) {
      nodes {
        ... on Repository {
          name
          nameWithOwner
          url
          description
          isFork
          owner {
            login
          }
          parent {
            nameWithOwner
            url
          }
        }
      }
    }
  }
}
"""

SECTION_PATTERN = re.compile(r"(?ms)^## Repositories[ \t]*\r?\n.*?(?=^## |\Z)")


def fetch_pinned_repos(username: str, token: str) -> list[dict]:
    payload = json.dumps(
        {"query": PINNED_REPOS_QUERY, "variables": {"login": username}}
    ).encode("utf-8")
    request = urllib.request.Request(
        GRAPHQL_ENDPOINT,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{username}-pinned-repos-sync",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(
            f"GitHub GraphQL request failed with HTTP {exc.code}: {detail}"
        ) from exc

    if body.get("errors"):
        raise RuntimeError(f"GitHub GraphQL returned errors: {json.dumps(body['errors'])}")

    user = (body.get("data") or {}).get("user")
    if user is None:
        raise RuntimeError(f"GitHub user '{username}' not found in GraphQL response.")

    nodes = (user.get("pinnedItems") or {}).get("nodes") or []
    return [node for node in nodes if node and node.get("nameWithOwner")]


def escape_table_cell(text: str) -> str:
    collapsed = " ".join(text.split())
    return collapsed.replace("|", r"\|")


def format_description(repo: dict) -> str:
    raw_desc = escape_table_cell(repo.get("description") or "")
    parent = repo.get("parent") if repo.get("isFork") else None
    if parent and parent.get("nameWithOwner") and parent.get("url"):
        fork_note = f"Forked from [{parent['nameWithOwner']}]({parent['url']})"
        return f"{fork_note} · {raw_desc}" if raw_desc else fork_note
    return raw_desc or "—"


def render_repositories_section(repos: list[dict], username: str) -> str:
    lines = ["## Repositories", ""]
    if not repos:
        lines.append("_No pinned repositories selected._")
        return "\n".join(lines) + "\n"

    lines.extend(
        [
            "| Repository | Description | Stars |",
            "| --- | --- | ---: |",
        ]
    )
    for repo in repos:
        slug = repo["nameWithOwner"]
        owner_login = (repo.get("owner") or {}).get("login") or ""
        display_name = (
            repo["name"] if owner_login.lower() == username.lower() else slug
        )
        badge_url = (
            f"https://img.shields.io/github/stars/{slug}"
            "?style=flat&label=Stars&color=ffab85&labelColor=242d39"
        )
        stargazers_url = f"https://github.com/{slug}/stargazers"
        description = format_description(repo)
        lines.append(
            f"| [{escape_table_cell(display_name)}]({repo['url']}) "
            f"| {description} "
            f"| [![Stars]({badge_url})]({stargazers_url}) |"
        )
    return "\n".join(lines) + "\n"


def update_readme_content(readme_text: str, section_markdown: str) -> str:
    match = SECTION_PATTERN.search(readme_text)
    if not match:
        raise ValueError("Could not find '## Repositories' section in README.md.")

    has_following_section = match.end() < len(readme_text)
    replacement = (
        section_markdown.rstrip("\n") + "\n\n"
        if has_following_section
        else section_markdown.rstrip("\n") + "\n"
    )
    return SECTION_PATTERN.sub(lambda _: replacement, readme_text, count=1)


def main() -> None:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError("GITHUB_TOKEN environment variable is required.")

    username = (
        os.environ.get("GITHUB_USERNAME")
        or os.environ.get("GITHUB_REPOSITORY_OWNER")
        or "DStevenFelix"
    ).strip()
    readme_path = Path(
        os.environ.get(
            "README_PATH",
            str(Path(__file__).resolve().parent.parent / "README.md"),
        )
    )

    repos = fetch_pinned_repos(username, token)
    section_markdown = render_repositories_section(repos, username)
    original = readme_path.read_text(encoding="utf-8")
    updated = update_readme_content(original, section_markdown)

    if updated != original:
        readme_path.write_text(updated, encoding="utf-8")
        print(f"Updated {readme_path} with {len(repos)} pinned repository(ies).")
        return

    print(f"No changes needed ({len(repos)} pinned repository(ies) already in sync).")


if __name__ == "__main__":
    main()
