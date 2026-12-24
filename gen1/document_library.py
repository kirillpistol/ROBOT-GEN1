"""Read-only catalog of the demonstration's bundled human-readable documents."""
from pathlib import Path

DOCS_ROOT = Path(__file__).resolve().parents[1] / "docs"
MAX_DOCUMENT_BYTES = 128 * 1024
DOCUMENTS = (
    ("demo-release", "Demonstration release", "Getting started", "DEMO_RELEASE.md"),
    ("architecture", "Role Lab architecture", "Getting started", "ARCHITECTURE.md"),
    ("startup", "Startup checklist", "Getting started", "STARTUP.md"),
    ("diagnostics", "Training diagnostics", "Diagnostics and QA", "DIAGNOSTICS.md"),
    ("sample-validation", "Virtual sample validation", "Diagnostics and QA", "SAMPLE_VALIDATION.md"),
    ("report-export", "Report exports", "Diagnostics and QA", "REPORT_EXPORT.md"),
    ("training-history", "Training history", "Diagnostics and QA", "TRAINING_HISTORY.md"),
    ("fire-docs-lab", "Executable documentation lab", "Diagnostics and QA", "FIRE_DOCUMENTATION_LAB.md"),
    ("fire-docs-qa", "Documentation regression", "Diagnostics and QA", "FIRE_LAB_REGRESSION.md"),
    ("fs-000", "FS-000 — Project description", "Fire documentation drafts", "fire-safety/README.md"),
    ("fs-001", "FS-001 — Document register", "Fire documentation drafts", "fire-safety/DOCUMENT_REGISTER.md"),
    ("fs-002", "FS-002 — Document review", "Fire documentation drafts", "fire-safety/DOCUMENT_REVIEW.md"),
    ("fs-003", "FS-003 — Training forms", "Fire documentation drafts", "fire-safety/TRAINING_FORMS.md"),
    ("fs-004", "FS-004 — Change control", "Fire documentation drafts", "fire-safety/CHANGE_CONTROL.md"),
    ("fs-005", "FS-005 — Behavior rulebook", "Fire documentation drafts", "fire-safety/BEHAVIOR_RULES.md"),
    ("fs-006", "FS-006 — Fictional situation cards", "Fire documentation drafts", "fire-safety/SITUATION_CARDS.md"),
    ("fs-007", "FS-007 — Situation review matrix", "Fire documentation drafts", "fire-safety/SCENARIO_REVIEW_MATRIX.md"),
)


def document_catalog() -> list[dict]:
    return [{"id": key, "title": title, "group": group}
            for key, title, group, _ in DOCUMENTS]


def read_document(document_id: str) -> dict:
    """Return a known bundled Markdown file as text, never execute its contents."""
    for key, title, group, filename in DOCUMENTS:
        if key == document_id:
            root = DOCS_ROOT.resolve()
            path = (root / filename).resolve()
            if not path.is_relative_to(root):
                raise ValueError("Invalid bundled document path.")
            with path.open("rb") as stream:
                data = stream.read(MAX_DOCUMENT_BYTES + 1)
            if len(data) > MAX_DOCUMENT_BYTES:
                raise ValueError("Bundled document exceeds the display limit.")
            return {"id": key, "title": title, "group": group,
                    "format": "markdown_text", "text": data.decode("utf-8")}
    raise ValueError("Unknown bundled document.")
