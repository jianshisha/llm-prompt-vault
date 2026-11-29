import json
from pathlib import Path

import pytest

from prompt_vault.store import PromptStore


@pytest.fixture
def store(tmp_path):
    p = tmp_path / "prompts.json"
    return PromptStore(str(p)), p


def test_add_and_get(store):
    s, _ = store
    s.add("greet", "hello", ["x"])
    assert s.get("greet")["content"] == "hello"
    assert s.get("greet")["tags"] == ["x"]


def test_search_case_insensitive(store):
    s, _ = store
    s.add("greet", "Hello World", ["greeting"])
    assert "greet" in s.search("hello")


def test_list_by_tag(store):
    s, _ = store
    s.add("a", "1", ["t1"])
    s.add("b", "2", ["t2"])
    assert s.list("t1") == ["a"]


def test_get_missing_raises(store):
    s, _ = store
    with pytest.raises(KeyError):
        s.get("nope")


def test_search_matches_whole_word_tags(store):
    s, _ = store
    s.add("a", "1", ["agent"])
    # "gen" is a substring of "agent" but not a whole tag word
    assert s.search("gen") == []
    assert s.search("agent") == ["a"]
