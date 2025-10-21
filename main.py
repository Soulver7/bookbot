import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    path = sys.argv[1]
    text = get_book_text(path)
    return text

from stats import num_words

from stats import char_count

print(f"Found {num_words()} total words.")

from stats import pretty_char_count

def alpha_pretty_char_count():
    list_of_dicts = pretty_char_count()
    for dicts in list_of_dicts:
        if dicts["char"].isalpha():
            print(f"{dicts["char"]}: {dicts["num"]}")

alpha_pretty_char_count()
