"""
CLI interface — argparse se commands handle karna.
"""

import argparse
import sys
from manager.snippet_manager import SnippetManager


def prompt_for_snippet():
    print("\n📝 Add a New Snippet")
    print("─" * 40)

    title = input("Title: ").strip()
    if not title:
        print("❌ Title cannot be empty.")
        sys.exit(1)

    language = input("Language (e.g. python, javascript, bash): ").strip()
    if not language:
        print("❌ Language cannot be empty.")
        sys.exit(1)

    tags_input = input("Tags (comma-separated, or Enter to skip): ").strip()
    tags = [t.strip() for t in tags_input.split(",") if t.strip()] if tags_input else []

    print("\nEnter your code. Type END on a new line when done:")
    print("─" * 40)

    code_lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        code_lines.append(line)

    code = "\n".join(code_lines)
    if not code.strip():
        print("❌ Code cannot be empty.")
        sys.exit(1)

    return title, code, language, tags


def build_parser():
    parser = argparse.ArgumentParser(
        prog="snippets",
        description="🗂️  CLI Code Snippet Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py add
  python main.py list
  python main.py list --lang python
  python main.py search "for loop"
  python main.py view 1234567890123
  python main.py copy 1234567890123
  python main.py delete 1234567890123
  python main.py stats
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    subparsers.add_parser("add", help="Add a new snippet")

    list_parser = subparsers.add_parser("list", help="List all snippets")
    list_parser.add_argument("--lang", "-l", metavar="LANGUAGE", help="Filter by language")

    search_parser = subparsers.add_parser("search", help="Search snippets")
    search_parser.add_argument("query", help="Search keyword")

    view_parser = subparsers.add_parser("view", help="View full snippet")
    view_parser.add_argument("id", help="Snippet ID")

    copy_parser = subparsers.add_parser("copy", help="Copy snippet to clipboard")
    copy_parser.add_argument("id", help="Snippet ID")

    delete_parser = subparsers.add_parser("delete", help="Delete a snippet")
    delete_parser.add_argument("id", help="Snippet ID")

    subparsers.add_parser("stats", help="Show collection stats")

    return parser


def run():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    manager = SnippetManager()

    if args.command == "add":
        title, code, language, tags = prompt_for_snippet()
        manager.add(title, code, language, tags)

    elif args.command == "list":
        manager.list_all(language=getattr(args, "lang", None))

    elif args.command == "search":
        manager.search(args.query)

    elif args.command == "view":
        manager.view(args.id)

    elif args.command == "copy":
        manager.copy_to_clipboard(args.id)

    elif args.command == "delete":
        manager.delete(args.id)

    elif args.command == "stats":
        manager.stats()
