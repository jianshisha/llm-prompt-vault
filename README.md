# llm-prompt-vault

A lightweight, versioned prompt library for LLM workflows. Store, tag, search and
reuse your prompts across projects — whether you run local models or hosted APIs.

## Features

- **Store** prompts as named records with tags
- **Search** by name, content, or tag (case-insensitive)
- **List** prompts, optionally filtered by tag
- **JSON-backed** — plain-text storage you can version with git
- **Zero dependencies** — standard library only

## Install

```bash
pip install -e .
```

## Quick start

```bash
# add a prompt
pvault add system-agent -c "You are a concise, direct assistant." -t system agent

# get it back
pvault get system-agent

# list all prompts
pvault list

# list by tag
pvault list -t agent

# search
pvault search "concise"
```

Or use it as a library:

```python
from prompt_vault.store import PromptStore

store = PromptStore("prompts.json")
store.add("summarizer", "Summarize in 3 bullet points.", ["summarization"])
print(store.search("summar"))
```

## Layout

```
prompt_vault/
  __init__.py     # version
  store.py        # PromptStore: add / get / search / list
  cli.py          # pvault command-line interface
tests/
  test_store.py   # pytest suite
prompts.example.json   # example prompt library
```

## Roadmap

- Version history / diffing for prompts
- Import/export to Markdown or YAML
- Template variables with Jinja-style substitution

## License

MIT