# Ye file ab sirf imports hai
# Aage yahan SnippetManager class aayegi
import json
import os
from models.snippet import Snippet

class SnippetManager:
    """Manages a collection of Snippet objects with file persistence."""

    def __init__(self, storage_file="snippets.json"):
        """
        storage_file: path to the JSON file where snippets are saved.
        We store it in the user's home directory so it works anywhere.
        """
        # os.path.expanduser("~") gives us the home directory cross-platform
        # e.g., /home/alice on Linux, C:\\Users\\alice on Windows
        home = os.path.expanduser("~")
        self.storage_file = os.path.join(home, ".snippet_manager", storage_file)

        # Create the directory if it doesn't exist yet
        os.makedirs(os.path.dirname(self.storage_file), exist_ok=True)

        # Load existing snippets from disk into memory
        self.snippets = self._load()



    def _load(self):
        """Load snippets from JSON file → list of Snippet objects.

        The leading underscore (_load) is a Python convention meaning
        "this is a private method, only used inside this class".
        """
        if not os.path.exists(self.storage_file):
            return []  # No file yet = no snippets = empty list

        try:
            with open(self.storage_file, "r") as f:
                data = json.load(f)  # Parse JSON string → Python list of dicts
            # Rebuild each dict back into a Snippet object
            return [Snippet.from_dict(item) for item in data]
        except (json.JSONDecodeError, KeyError) as e:
            print(f"⚠️  Warning: Could not load snippets file ({e}). Starting fresh.")
            return []



    def _save(self):
        """Save all Snippet objects → JSON file.

        Called automatically after any add/delete/edit operation.
        """
        with open(self.storage_file, "w") as f:
            # Convert each Snippet object to a dict, then dump as JSON
            json.dump([s.to_dict() for s in self.snippets], f, indent=2)
            # indent=2 makes the JSON human-readable (pretty-printed)



    def add(self, title, code, language, tags=None):
        """Create and save a new snippet."""
        snippet = Snippet(title=title, code=code, language=language, tags=tags)
        self.snippets.append(snippet)
        self._save()
        print(f"\n✅ Snippet '{title}' saved with ID: {snippet.id}")
        return snippet



    def _find_by_id(self, snippet_id):
        """Helper: find a snippet by ID. Returns None if not found."""
        for snippet in self.snippets:
            if snippet.id == snippet_id:
                return snippet
        print(f"\n❌ No snippet found with ID: {snippet_id}")
        return None



    def list_all(self, language=None):
        """List all snippets, optionally filtered by language."""
        results = self.snippets

        if language:
            results = [s for s in results if s.language == language.lower()]

        if not results:
            print("\n📭 No snippets found.")
            return

        print(f"\n📚 {len(results)} snippet(s) found:\n")
        for snippet in results:
            snippet.display(show_code=False)  # List view: no code, just metadata





    def search(self, query):
        """Search snippets by keyword (title, tag, language, or code)."""
        results = [s for s in self.snippets if s.matches_search(query)]

        if not results:
            print(f"\n🔍 No snippets matched '{query}'.")
            return

        print(f"\n🔍 {len(results)} result(s) for '{query}':\n")
        for snippet in results:
            snippet.display(show_code=False)



    def view(self, snippet_id):
        """View a single snippet with full code."""
        snippet = self._find_by_id(snippet_id)
        if snippet:
            snippet.display(show_code=True)


    def delete(self, snippet_id):
        """Delete a snippet by ID."""
        snippet = self._find_by_id(snippet_id)
        if snippet:
            self.snippets.remove(snippet)
            self._save()
            print(f"\n🗑️  Snippet '{snippet.title}' deleted.")



    def stats(self):
        """Snippet collection ki summary dikhao"""
        if not self.snippets:
            print("\n📭 No snippets saved yet.")
            return

        # har language ke snippets count karo
        lang_count = {}
        all_tags = []

        for s in self.snippets:
            lang_count[s.language] = lang_count.get(s.language, 0) + 1
            all_tags.extend(s.tags)

        print("\n📊 Your Snippet Collection Stats")
        print("=" * 40)
        print(f"  Total snippets : {len(self.snippets)}")
        print(f"  Languages used : {len(lang_count)}")
        print(f"  Total tags     : {len(set(all_tags))} unique")
        print("\n  By language:")
        for lang, count in sorted(lang_count.items(), key=lambda x: -x[1]):
            bar = "█" * count
            print(f"    {lang:<12} {bar} ({count})")
        print("=" * 40)