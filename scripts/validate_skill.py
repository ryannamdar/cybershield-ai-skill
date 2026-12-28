from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

skill_path = ROOT / "SKILL.md"
readme_path = ROOT / "README.md"
require(skill_path.is_file(), "Missing SKILL.md")
require(readme_path.is_file(), "Missing README.md")

if skill_path.is_file():
    skill = skill_path.read_text(encoding="utf-8")
    require(skill.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
    parts = skill.split("---", 2)
    require(len(parts) == 3, "SKILL.md frontmatter must have closing ---")
    if len(parts) == 3:
        frontmatter = parts[1]
        name = re.search(r"(?m)^name:\s*([^\s]+)\s*$", frontmatter)
        description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
        require(name is not None, "Frontmatter must contain name")
        require(description is not None, "Frontmatter must contain description")
        if name:
            require(name.group(1) == ROOT.name, "Frontmatter name must match repository name")
            require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1)) is not None,
                    "Frontmatter name must be kebab-case")
        if description:
            require(len(description.group(1).strip()) <= 1024,
                    "Frontmatter description must be <=1024 characters")
    require(len(skill.strip()) > 500, "SKILL.md appears too short")

if readme_path.is_file():
    readme = readme_path.read_text(encoding="utf-8")
    require(re.search(r"(?m)^#\s+\S", readme) is not None, "README needs a top-level heading")
    for target in re.findall(r"\[[^]]+\]\(([^)]+)\)", readme):
        if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) and not target.startswith("#"):
            require((readme_path.parent / target.split("#", 1)[0]).is_file(),
                    f"README link does not resolve: {target}")

for relative in (
    "references/security-assessment-playbook.md",
    "references/secure-development.md",
    "references/incident-response.md",
):
    require((ROOT / relative).is_file(), f"Missing reference guide: {relative}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("CyberShield AI skill validation passed.")
