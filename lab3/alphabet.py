
class Alphabet:
    lang = "UA"
    letters = list("абвгґдеєжзиіїйклмнопрстуфхцчшщьюя")

    def __init__(self, lang=lang, letters=letters):
        self.lang = lang
        self.letters = letters

    def print_alphabet(self):
        print("".join(self.letters))

    def letters_num(self):
        return len(self.letters)

    def is_ua_lang(self, text):
        text = text.lower()
        return all(ch in self.letters or ch.isspace() for ch in text)


class EngAlphabet(Alphabet):
    __en_letters_num = 26

    def __init__(self):
        super().__init__("EN", list("abcdefghijklmnopqrstuvwxyz"))

    def is_en_letter(self, text):
        return all(ch.lower() in self.letters for ch in text)

    def letters_num(self):
        return self.__en_letters_num

    @staticmethod
    def example():
        return "This is an example of English text."
