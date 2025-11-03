from stats import count_num_words, sort_char_counts
from stats import get_char_counts
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return file_contents

def parse_args(args: list[str]):
    if len(args) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    return args[1]

def main():
    book_path = parse_args(sys.argv)
    book_contents = get_book_text(book_path)
    num_words = count_num_words(book_contents)
    char_counts = get_char_counts(book_contents)
    char_dict = sort_char_counts(char_counts)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char_ob in char_dict:
        char = str(char_ob["char"])
        if char.isalpha():
            print(f"{char_ob["char"]}: {char_ob["num"]}")
    print("============= END ===============")

main()
