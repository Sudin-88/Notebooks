from pathlib import Path
import re

ROOT = Path(r"d:\Backup\Downloads\Courses\Github ma rakheko-copied-no original\Notebooks\Remote-Sensing")

# Match every $$...$$ block, including weird newline placements.
pattern = re.compile(r"\$\$(.*?)\$\$", re.DOTALL)

files_changed = 0
equations_changed = 0

for md_file in ROOT.rglob("*.md"):
    text = md_file.read_text(encoding="utf-8")

    def normalize(match):
        global equations_changed

        content = match.group(1)

        # Normalize line endings
        content = content.replace("\r\n", "\n").replace("\r", "\n")

        # Remove surrounding blank lines/spaces
        content = content.strip()

        equations_changed += 1

        return f"$$\n{content}\n$$"

    new_text = pattern.sub(normalize, text)

    if new_text != text:
        md_file.write_text(new_text, encoding="utf-8")
        files_changed += 1
        print(f"✓ {md_file}")

print()
print(f"Files changed      : {files_changed}")
print(f"Equations normalized: {equations_changed}")