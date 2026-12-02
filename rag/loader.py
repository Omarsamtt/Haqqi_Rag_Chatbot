"""Step 1: load the raw documents of the knowledge base (.txt, .md, .pdf)."""
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Document:
    source: str   # file name, used to cite the source
    title: str
    text: str


def _read_pdf(path: Path) -> str:
    from pypdf import PdfReader
    return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)


def load_documents(data_dir: Path) -> list[Document]:
    docs = []
    for path in sorted(data_dir.iterdir()):
        if path.suffix.lower() in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8")
        elif path.suffix.lower() == ".pdf":
            text = _read_pdf(path)
        else:
            continue
        # The first line "Title: ..." is used as the document title if present.
        first, _, rest = text.partition("\n")
        if first.lower().startswith("title:"):
            title, body = first.split(":", 1)[1].strip(), rest.strip()
        else:
            title, body = path.stem.replace("_", " "), text.strip()
        docs.append(Document(source=path.name, title=title, text=body))
    return docs
