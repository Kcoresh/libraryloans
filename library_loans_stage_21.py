# === Stage 21: История изменений ===
# Project: LibraryLoans
import datetime

class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre
        self.status = "в библиотеке"
        self.change_history = []

    def log_change(self, description):
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "description": description
        }
        self.change_history.append(entry)
        return entry

    def get_history(self):
        return list(self.change_history)

    def __str__(self):
        return f"{self.title} ({self.author}, {self.genre}) - {self.status}"
