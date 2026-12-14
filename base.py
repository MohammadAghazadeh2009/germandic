import csv
from word import Word

class WordsList():
    def __init__(self, filename="words-list.csv"):
        self.filename = filename
        self.words = []
        self.load_words()

    def add_word(self, word):
        self.words.append(word)
        self.save_words()
        print("New word is in your list now!!")

    def remove_word(self, word):
        for w in self.words:
            if w.word == word:
                self.words.remove(w)
                self.save_words()
                print("Word deleted")
                return
        print("Word not found")

    def show_words(self):
        if not self.words:
            print("there is no word to show!:(")
        else:
            for i, word in enumerate(self.words, 1):
                print(f"//{i}//==>> {word.word} || {word.meaning} || {word.example} || {word.level}")

    def save_words(self):
        with open(self.filename, 'w', newline='') as file:
            writer = csv.writer(file)
            for word in self.words:
                writer.writerow(word.to_list())

    def load_words(self):
        try:
            with open(self.filename, "r", encoding='utf-8') as file:
                reader = csv.reader(file)
                self.words = [Word.from_list(row) for row in reader]
        except FileNotFoundError:
            self.words = []

def show_menu():
    print("1 == > add")
    print("2 == > remove")
    print("3 == > show list")
    print("4 == > breake")

