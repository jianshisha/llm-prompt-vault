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

## Examples

### Keep a JSON response contract with the prompt

Run these commands in a new directory. The CLI writes `prompts.json` in the
current directory, and adding the same name again replaces its contents.

```bash
pvault add ticket-v1 -t support system -c 'Choose shipping or returns. Reply with JSON only, e.g. {"topic": "shipping", "urgent": false}.'
pvault get ticket-v1
pvault add ticket-v2 -t support system -c 'Choose shipping or returns. Return JSON with keys topic and urgent (boolean).'
pvault list -t support
```

`get` prints the prompt text, not the tags or the full record.
The second wording has its own name, so you can still retrieve both versions.
The last command lists `ticket-v1` and `ticket-v2`.

### Select few-shot examples by topic

Store each example separately. An exact tag filter lets you reuse just the
relevant examples without pulling in unrelated tickets.

```python
from prompt_vault.store import PromptStore

store = PromptStore("examples.json")
store.add("return-1", "Q: Can I return a gift?\nA: Ask for the gift receipt.", ["returns"])
store.add("return-2", "Q: My item arrived broken.\nA: Offer a replacement.", ["returns"])
store.add("ship-1", "Q: Where is my order?\nA: Ask for the tracking number.", ["shipping"])

examples = [store.get(name)["content"] for name in store.list(tag="returns")]
prompt = "\n\n".join([*examples, "Q: The box arrived damaged. What now?\nA:"])
print(prompt)
```

The two returns examples appear in name order before the new question.
Both workflows prepare text locally; neither sends a request to a model.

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
