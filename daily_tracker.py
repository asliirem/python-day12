class JournalEntry:
    def __init__(self, date, text):
        self.date = date
        self.text = text


class Journal:
    def __init__(self):
        self.entries = []

    def add_entry(self, date, text):
        entry = JournalEntry(date, text)
        self.entries.append(entry)

    def list_entries(self):
        print("📔 Günlüklerim")
        print("-" * 30)
        for entry in self.entries:
            print(entry.date)
            print(entry.text)
            print("-" * 30)

    def search(self, keyword):
        found = False

        for entry in self.entries:
            if keyword.lower() in entry.text.lower():
                print(entry.date)
                print(entry.text)
                print("-" * 30)
                found = True

        if not found:
            print("Bu kelimeyle eşleşen bir günlük bulunamadı.")


journal = Journal()

journal.add_entry(
    "31-12-2025",
    "Bugün kendimi daha motive hissettim. Uzun zamandır ilk defa daha sakindim."
)

journal.add_entry(
    "01-01-2026",
    "Yeni yıla biraz umutla ama biraz da yorgun başladım."
)

journal.list_entries()

print("\n🔍 Arama sonucu:")
journal.search("motive")
