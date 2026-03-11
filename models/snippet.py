"""
Snippet data model.
Represents a single code snippet with serialization and search methods.
"""


import datetime
import time


# ──────────────────────────────────────────────
# STEP 1: The Snippet Class (Data Model)
# ──────────────────────────────────────────────
# Think of a class as a "blueprint". Every snippet you save
# will be an *object* created from this blueprint.

class Snippet:
    """Represents a single code snippet."""

    def __init__(self, title, code, language, tags=None, snippet_id=None, created_at=None):
        # 'self' refers to THIS specific snippet object
        self.id = snippet_id or self._generate_id()
        self.title = title
        self.code = code
        self.language = language.lower()
        self.tags = tags or []  # Default to empty list if no tags given
        self.created_at = created_at or datetime.datetime.now().isoformat()

    def _generate_id(self):
        """Generate a simple unique ID based on timestamp."""
        # We use a timestamp so IDs are always unique and sortable
        import time
        return str(int(time.time() * 1000))  # milliseconds since epoch

    def to_dict(self):
        """Convert this Snippet object → Python dictionary (for saving to JSON).

        WHY: JSON files can't store Python objects directly.
        We convert to a dict first, then json.dump() handles the rest.
        """
        return {
            "id": self.id,
            "title": self.title,
            "code": self.code,
            "language": self.language,
            "tags": self.tags,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data):
        """Convert a dictionary (loaded from JSON) → Snippet object.

        WHY: When we load from JSON we get plain dicts back.
        This 'classmethod' is a factory that rebuilds our objects.

        @classmethod means we call it on the CLASS itself, not an instance:
            Snippet.from_dict(data)   ✅
            my_snippet.from_dict(data) ✅ (but unusual)
        """
        return cls(
            title=data["title"],
            code=data["code"],
            language=data["language"],
            tags=data.get("tags", []),  # .get() avoids KeyError if missing
            snippet_id=data["id"],
            created_at=data["created_at"]
        )

    def matches_search(self, query):
        """Check if this snippet matches a search query.

        Searches across: title, language, tags, and even the code itself.
        Case-insensitive so 'python' matches 'Python'.
        """
        query = query.lower()
        return (
                query in self.title.lower() or
                query in self.language.lower() or
                query in self.code.lower() or
                any(query in tag.lower() for tag in self.tags)  # check each tag
        )

    def display(self, show_code=True):
        """Pretty-print this snippet to the terminal."""
        print("\n" + "=" * 55)
        print(f"  📌 [{self.id}] {self.title}")
        print(f"  🔤 Language : {self.language.capitalize()}")
        print(f"  🏷️  Tags     : {', '.join(self.tags) if self.tags else 'none'}")
        print(f"  📅 Saved    : {self.created_at[:10]}")
        if show_code:
            print("  " + "-" * 51)
            for line in self.code.splitlines():
                print(f"  {line}")
        print("=" * 55)