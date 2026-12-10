"""Load the knowledge base: every data/kb/*.md file is split into chunks at '## ' headings."""

from pathlib import Path

from triage import config
from triage.schemas import KBChunk


def load_kb(kb_dir: str | None = None) -> list[KBChunk]:
    chunks: list[KBChunk] = []
    for path in sorted(Path(kb_dir or config.KB_DIR).glob("*.md")):
        title, lines = path.stem, []
        for line in path.read_text().splitlines():
            if line.startswith("## "):
                if lines:
                    chunks.append(
                        KBChunk(source=path.name, title=title, text="\n".join(lines).strip())
                    )
                title, lines = line[3:].strip(), []
            elif not line.startswith("# "):
                lines.append(line)
        if lines:
            chunks.append(KBChunk(source=path.name, title=title, text="\n".join(lines).strip()))
    return [c for c in chunks if c.text]
