class Vocabulary:
    def __init__(self):
        self.words = []

    def add_word(self, word):
        if word not in self.words:
            self.words.append(word)

    def remove_word(self, word):
        if word in self.words:
            self.words.remove(word)

    def get_words(self):
        return self.words