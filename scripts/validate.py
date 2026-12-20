#!/usr/bin/env python3
"""Check portable skill packages, discovery manifests and local documentation."""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("Install validation dependencies: python3 -m pip install -r requirements-dev.txt")

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)")
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FORBIDDEN = {".git", ".system", ".DS_Store", "__pycache__", "node_modules"}
EXTENSIONS = (".swp", ".swo", ".pyc", ".pyo", "~")


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if not text.startswith("---\n") or len(parts) != 3:
        raise ValueError("missing YAML frontmatter")
    data = yaml.safe_load(parts[1])
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data


def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check():
    errors = []
    catalog = load_json("catalog.json")
    names = [row["name"] for row in catalog["skills"]]
    actual = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    if len(names) != len(set(names)):
        errors.append("catalog.json: duplicate skill names")
    if set(names) != actual:
        errors.append(f"catalog/disk mismatch: {sorted(set(names) ^ actual)}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for row in catalog["skills"]:
        name = row["name"]
        if not SKILL_NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{name}: invalid skill name")
            continue
        folder = ROOT / "skills" / name
        try:
            data = frontmatter(folder / "SKILL.md")
            if data.get("name") != name:
                errors.append(f"{name}: frontmatter name differs from directory")
            desc = data.get("description")
            if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
                errors.append(f"{name}: description must contain 1–1024 characters")
            if data.get("disable-model-invocation") is True:
                policy = yaml.safe_load((folder / "agents/openai.yaml").read_text())
                if policy.get("policy", {}).get("allow_implicit_invocation") is not False:
                    errors.append(f"{name}: explicit invocation policy not preserved")
            if row["license"] != "UNSPECIFIED" and not (folder / "LICENSE").is_file():
                errors.append(f"{name}: missing upstream LICENSE")
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors.append(f"{name}: {exc}")
        if f"(skills/{name}/SKILL.md)" not in readme:
            errors.append(f"{name}: missing README entry")

    expected_paths = {f"./skills/{name}" for name in names}
    claude = load_json(".claude-plugin/plugin.json")
    cursor = load_json(".cursor-plugin/plugin.json")
    market = load_json(".claude-plugin/marketplace.json")
    if set(claude["skills"]) != expected_paths or len(claude["skills"]) != len(names):
        errors.append("Claude plugin does not expose exactly the catalog skills")
    if cursor.get("skills") != "./skills/":
        errors.append("Cursor plugin must point to ./skills/")
    for manifest in [claude, cursor]:
        if manifest["name"] != catalog["name"] or manifest["version"] != catalog["version"]:
            errors.append("plugin name/version differs from catalog")
    if len(market["plugins"]) != 1:
        errors.append("marketplace must expose this single plugin")
    else:
        plugin = market["plugins"][0]
        if plugin["name"] != catalog["name"] or plugin["source"] != "./":
            errors.append("marketplace plugin source differs from repository root")

    for path in (ROOT / "skills").rglob("*"):
        relative = path.relative_to(ROOT)
        if path.name in FORBIDDEN or path.name.endswith(EXTENSIONS):
            errors.append(f"unexpected export artifact: {relative}")
        if path.is_symlink():
            errors.append(f"package must be self-contained, found symlink: {relative}")

    markdown = [ROOT / "README.md", ROOT / "THIRD_PARTY_NOTICES.md"]
    markdown.extend((ROOT / "skills").rglob("*.md"))
    for path in markdown:
        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            url = urlsplit(target.strip("<>"))
            if url.scheme or target.startswith("#"):
                continue
            dest = path.parent / unquote(url.path)
            if not dest.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing local link {target}")
        if path.name == "SKILL.md":
            if "${CLAUDE_PLUGIN_ROOT}" in text or "/Users/" in text:
                errors.append(f"{path.relative_to(ROOT)}: installation-specific path")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    counts = Counter(row["category"] for row in catalog["skills"])
    print(f"OK: {len(names)} skills, {len(counts)} categories, 2 plugin manifests, local links and invocation policies.")
    return 0


if __name__ == "__main__":
    sys.exit(check())
