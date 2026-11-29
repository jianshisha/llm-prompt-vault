"""Storage layer for prompts: JSON-backed, taggable, searchable."""
import json
from pathlib import Path
from typing import Optional


class PromptStore:
    """A simple file-backed prompt store.

    Prompts are stored as JSON records with a name, content, and tags.
    """

    def __init__(self, path: str = "prompts.json"):
        self.path = Path(path)
        self._data: dict = {"prompts": {}}
        self._load()

    def _load(self) -> None:
        if self.path.exists():
            self._data = json.loads(self.path.read_text(encoding="utf-8"))

    def _save(self) -> None:
        self.path.write_text(
            json.dumps(self._data, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    def add(self, name: str, content: str, tags: Optional[list[str]] = None) -> str:
        self._data["prompts"][name] = {"content": content, "tags": tags or []}
        self._save()
        return name

    def get(self, name: str) -> dict:
        if name not in self._data["prompts"]:
            raise KeyError(f"prompt not found: {name}")
        return self._data["prompts"][name]

    def search(self, query: str) -> list[str]:
        q = query.lower()
        results = []
        for name, p in self._data["prompts"].items():
            tags = {t.lower() for t in p["tags"]}
            if q in name.lower() or q in p["content"].lower() or q in tags:
                results.append(name)
        return sorted(results)

    def list(self, tag: Optional[str] = None) -> list[str]:
        names = []
        for name, p in self._data["prompts"].items():
            if tag is None or tag in p["tags"]:
                names.append(name)
        return sorted(names)
