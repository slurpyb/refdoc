#!/usr/bin/env python3

import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple
import urllib.request

UPSTREAM_URL = "https://panda-css.com/llms-full.txt"
CACHE_FILE = "panda-llms-full.txt"
VERSION_FILE = ".docs-version.json"
OUTPUT_DIR = "docs/pandacss"

TopicWithHash = Tuple[str, str, str]


def download_upstream() -> str:
    with urllib.request.urlopen(UPSTREAM_URL) as response:
        content = response.read().decode("utf-8")
    return content


def compute_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def load_version_info() -> dict:
    if Path(VERSION_FILE).exists():
        with open(VERSION_FILE, "r") as f:
            return json.load(f)
    return {"last_updated": None, "upstream_hash": None, "topic_hashes": {}}


def save_version_info(info: dict):
    with open(VERSION_FILE, "w") as f:
        json.dump(info, f, indent=2)


def extract_topic_from_content(content: str, topic_name: str) -> str:
    pattern = rf"^## {re.escape(topic_name)}$"
    lines = content.split("\n")

    topic_lines = []
    in_topic = False

    for i, line in enumerate(lines):
        if re.match(pattern, line):
            in_topic = True
            topic_lines.append(line)
            continue

        if in_topic:
            if line.strip() == "---":
                break
            elif re.match(r"^## ", line):
                break
            topic_lines.append(line)

    return "\n".join(topic_lines)


def parse_sections_and_topics(content: str) -> Dict[str, List[TopicWithHash]]:
    sections = {}
    current_section = None

    section_pattern = r"^# ([A-Z][a-zA-Z\s]+)$"
    topic_pattern = r"^## (.+)$"

    lines = content.split("\n")
    i = 0

    while i < len(lines):
        line = lines[i]

        section_match = re.match(section_pattern, line)
        if section_match:
            section_name = section_match.group(1).strip()
            if section_name not in [
                "Panda CSS Complete Documentation",
                "Table of Contents",
            ]:
                current_section = section_name
                if current_section not in sections:
                    sections[current_section] = []
            i += 1
            continue

        topic_match = re.match(topic_pattern, line)
        if topic_match and current_section:
            topic_name = topic_match.group(1).strip()

            topic_content = [line]
            i += 1

            while i < len(lines):
                if lines[i].strip() == "---":
                    break
                elif re.match(topic_pattern, lines[i]):
                    i -= 1
                    break
                elif re.match(section_pattern, lines[i]):
                    i -= 1
                    break

                topic_content.append(lines[i])
                i += 1

            content_str = "\n".join(topic_content).strip()

            if content_str:
                topic_hash = compute_hash(content_str)
                sections[current_section].append((topic_name, content_str, topic_hash))

        i += 1

    return sections


def detect_changes(old_version: dict, new_content: str) -> Dict[str, Any]:
    new_hash = compute_hash(new_content)

    if old_version.get("upstream_hash") == new_hash:
        return {
            "changed": False,
            "upstream_hash": new_hash,
            "message": "No changes detected",
        }

    new_sections = parse_sections_and_topics(new_content)
    old_topic_hashes = old_version.get("topic_hashes", {})

    added_topics = []
    modified_topics = []
    removed_topics = set(old_topic_hashes.keys())

    for section, topics in new_sections.items():
        for topic_name, content, topic_hash in topics:
            topic_key = f"{section}::{topic_name}"

            if topic_key in removed_topics:
                removed_topics.remove(topic_key)

            if topic_key not in old_topic_hashes:
                added_topics.append(
                    {"section": section, "topic": topic_name, "hash": topic_hash}
                )
            elif old_topic_hashes[topic_key] != topic_hash:
                modified_topics.append(
                    {
                        "section": section,
                        "topic": topic_name,
                        "old_hash": old_topic_hashes[topic_key],
                        "new_hash": topic_hash,
                    }
                )

    return {
        "changed": True,
        "upstream_hash": new_hash,
        "added": added_topics,
        "modified": modified_topics,
        "removed": list(removed_topics),
        "summary": f"{len(added_topics)} added, {len(modified_topics)} modified, {len(removed_topics)} removed",
    }


def update_documentation(changes: dict, new_content: str):
    from extract_topics import SECTION_TO_DIR, slugify, write_topic_files

    new_sections = parse_sections_and_topics(new_content)

    updated_files = []

    for item in changes.get("added", []):
        section = item["section"]
        topic = item["topic"]

        dir_name = SECTION_TO_DIR.get(section)
        if not dir_name:
            print(f"Warning: No directory mapping for section '{section}'")
            continue

        for section_name, topics in new_sections.items():
            if section_name == section:
                for topic_name, content, _ in topics:
                    if topic_name == topic:
                        filename = slugify(topic_name) + ".md"
                        file_path = Path(OUTPUT_DIR) / dir_name / filename
                        file_path.parent.mkdir(parents=True, exist_ok=True)

                        with open(file_path, "w") as f:
                            f.write(content)

                        updated_files.append(str(file_path))
                        print(f"✅ Added: {file_path}")

    for item in changes.get("modified", []):
        section = item["section"]
        topic = item["topic"]

        dir_name = SECTION_TO_DIR.get(section)
        if not dir_name:
            continue

        for section_name, topics in new_sections.items():
            if section_name == section:
                for topic_name, content, _ in topics:
                    if topic_name == topic:
                        filename = slugify(topic_name) + ".md"
                        file_path = Path(OUTPUT_DIR) / dir_name / filename

                        with open(file_path, "w") as f:
                            f.write(content)

                        updated_files.append(str(file_path))
                        print(f"🔄 Updated: {file_path}")

    for topic_key in changes.get("removed", []):
        section, topic = topic_key.split("::", 1)

        dir_name = SECTION_TO_DIR.get(section)
        if not dir_name:
            continue

        filename = slugify(topic) + ".md"
        file_path = Path(OUTPUT_DIR) / dir_name / filename

        if file_path.exists():
            file_path.unlink()
            updated_files.append(str(file_path))
            print(f"❌ Removed: {file_path}")

    return updated_files


def create_update_summary(changes: dict, updated_files: List[str]) -> str:
    summary = f"""# Documentation Update Summary

**Date**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Upstream**: {UPSTREAM_URL}
**New Hash**: {changes["upstream_hash"][:12]}

## Changes

- **Added**: {len(changes.get("added", []))} topics
- **Modified**: {len(changes.get("modified", []))} topics
- **Removed**: {len(changes.get("removed", []))} topics

## Updated Files ({len(updated_files)})

"""

    for file_path in sorted(updated_files):
        summary += f"- `{file_path}`\n"

    if changes.get("added"):
        summary += "\n### Added Topics\n\n"
        for item in changes["added"]:
            summary += f"- **{item['section']}**: {item['topic']}\n"

    if changes.get("modified"):
        summary += "\n### Modified Topics\n\n"
        for item in changes["modified"]:
            summary += f"- **{item['section']}**: {item['topic']}\n"

    if changes.get("removed"):
        summary += "\n### Removed Topics\n\n"
        for topic_key in changes["removed"]:
            section, topic = topic_key.split("::", 1)
            summary += f"- **{section}**: {topic}\n"

    return summary


def main():
    print("PandaCSS Documentation Updater")
    print("=" * 50)

    version_info = load_version_info()

    new_content = download_upstream()

    with open(CACHE_FILE, "w") as f:
        f.write(new_content)
    print(f"✅ Cached to {CACHE_FILE}")

    changes = detect_changes(version_info, new_content)

    if not changes["changed"]:
        print("\n✨ Documentation is up to date!")
        print(f"Last updated: {version_info.get('last_updated', 'Never')}")
        return

    print(f"\n📊 Changes detected: {changes['summary']}")
    print("\nUpdating documentation...")

    updated_files = update_documentation(changes, new_content)

    new_sections = parse_sections_and_topics(new_content)
    new_topic_hashes = {}
    for section, topics in new_sections.items():
        for topic_name, _, topic_hash in topics:
            topic_key = f"{section}::{topic_name}"
            new_topic_hashes[topic_key] = topic_hash

    new_version_info = {
        "last_updated": datetime.now().isoformat(),
        "upstream_hash": changes["upstream_hash"],
        "topic_hashes": new_topic_hashes,
    }
    save_version_info(new_version_info)

    summary = create_update_summary(changes, updated_files)
    summary_file = f"UPDATE-{datetime.now().strftime('%Y%m%d-%H%M%S')}.md"
    with open(summary_file, "w") as f:
        f.write(summary)

    print(f"\n✅ Update complete!")
    print(f"📄 Summary: {summary_file}")
    print(f"\nUpdated {len(updated_files)} files")


if __name__ == "__main__":
    main()
