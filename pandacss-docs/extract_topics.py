#!/usr/bin/env python3
"""
Extract topics from Panda CSS monolithic documentation file.
Splits llms-full.txt into focused markdown files organized by category.
"""

import re
from pathlib import Path
from typing import Dict, List, Tuple

SECTION_TO_DIR = {
    "Overview": "overview",
    "Installation": "installation",
    "Concepts": "concepts",
    "Theming": "theming",
    "Utilities": "styling",
    "Customization": "customization",
    "Guides": "guides",
    "Migration": "migration",
    "References": "reference",
}


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[-\s]+", "-", text)
    return text.strip("-")


TopicList = List[Tuple[str, str]]
SectionTopicsMap = Dict[str, TopicList]


def extract_topics(file_path: str) -> SectionTopicsMap:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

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
                sections[current_section].append((topic_name, content_str))

        i += 1

    return sections


def write_topic_files(sections: SectionTopicsMap, output_dir: str):
    output_path = Path(output_dir)

    for section_name, topics in sections.items():
        dir_name = SECTION_TO_DIR.get(section_name)
        if not dir_name:
            print(
                f"Warning: No directory mapping for section '{section_name}', skipping..."
            )
            continue

        section_dir = output_path / dir_name
        section_dir.mkdir(parents=True, exist_ok=True)

        for topic_name, content in topics:
            filename = slugify(topic_name) + ".md"
            file_path = section_dir / filename

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)

            print(f"Created: {file_path}")


def main():
    input_file = "panda-llms-full.txt"
    output_dir = "docs/pandacss"

    print(f"Extracting topics from {input_file}...")
    sections = extract_topics(input_file)

    print(f"\nFound {len(sections)} sections:")
    for section, topics in sections.items():
        print(f"  - {section}: {len(topics)} topics")

    print(f"\nWriting topic files to {output_dir}...")
    write_topic_files(sections, output_dir)

    print("\n✅ Extraction complete!")


if __name__ == "__main__":
    main()
