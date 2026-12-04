from dataclasses import dataclass
from pathlib import Path
import re

@dataclass(frozen=True)
class ProjectDocument:
    project: str
    document_type: str
    source_path: str
    content: str

# Compulsory files that fallback to default if not provided
GUIDANCE_FILES = (
    ("design-guidelines.md", "design_guidelines"),
    ("project-conventions.md", "project_conventions")
)

# Only accepts project names with no spaces or separated with "-".
PROJECT_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def resolve_project_documents(
        project: str,
        docs_root: Path | None = None
) -> list[ProjectDocument]:
    """Return the guidance and Markdown references for one project."""
    if not PROJECT_SLUG.fullmatch(project):
        raise ValueError(f"Invalid project slug: {project!r}")

    if docs_root is None:
        # app/docs
        docs_root = Path(__file__).resolve().parents[1] / "docs"
    docs_root = docs_root.resolve()

    projects_root = docs_root / "projects"
    project_dir = projects_root / project

    # Only accept a project folder directly under projects/.
    if project_dir.is_symlink():
        # rejects shortcuts to another project folder
        raise ValueError("Project folder cannot be a symlink")
    if project_dir.resolve().parent != projects_root.resolve():
        raise ValueError(f"Project must be a direct child of projects/: {project!r}")
    if not project_dir.is_dir():
        raise FileNotFoundError(f"Project folder not found: {project_dir}")

    documents: list[ProjectDocument] = []

    for filename, document_type in GUIDANCE_FILES:
        project_file = project_dir / filename
        shared_file = docs_root / filename
        # Fallback if file is not defined within the project
        source_file = project_file if project_file.is_file() else shared_file

        if not source_file.is_file():
            raise FileNotFoundError(f"Guidance file not found: {source_file}")

        documents.append(
            ProjectDocument(
                project=project,
                document_type=document_type,
                source_path=source_file.relative_to(docs_root).as_posix(),
                content=source_file.read_text(encoding="utf-8")
            )
        )

    references_dir = project_dir / "references"
    if references_dir.is_dir():
        for source_file in sorted(references_dir.rglob("*.md")):
            if not source_file.is_file():
                continue

            documents.append(
                ProjectDocument(
                    project=project,
                    document_type="reference",
                    source_path=source_file.relative_to(docs_root).as_posix(),
                    content=source_file.read_text(encoding="utf-8"),
                )
            )

    return documents