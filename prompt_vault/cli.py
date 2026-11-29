"""Command-line interface for the prompt vault."""
import argparse

from .store import PromptStore


def main() -> None:
    parser = argparse.ArgumentParser(prog="pvault", description="Versioned prompt library")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="add a prompt")
    p_add.add_argument("name")
    p_add.add_argument("--content", "-c", required=True)
    p_add.add_argument("--tags", "-t", nargs="*", default=[])

    p_get = sub.add_parser("get", help="get a prompt")
    p_get.add_argument("name")

    p_list = sub.add_parser("list", help="list prompts, optionally by tag")
    p_list.add_argument("--tag", "-t", default=None)

    p_search = sub.add_parser("search", help="search prompts")
    p_search.add_argument("query")

    args = parser.parse_args()
    store = PromptStore()

    if args.cmd == "add":
        store.add(args.name, args.content, args.tags)
        print(f"added: {args.name}")
    elif args.cmd == "get":
        try:
            print(store.get(args.name)["content"])
        except KeyError as e:
            print(e)
    elif args.cmd == "list":
        for n in store.list(args.tag):
            print(n)
    elif args.cmd == "search":
        for n in store.search(args.query):
            print(n)


if __name__ == "__main__":
    main()
