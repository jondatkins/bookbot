from stats import get_num_words
from stats import get_char_count
from stats import sort_on
from stats import get_sorted_list
import sys


def get_book_text(path_to_file):
    with open(path_to_file) as f:
        # f is a file object
        file_contents = f.read()
        return file_contents


def main():
    # book_text = get_book_text("./books/frankenstein.txt")
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_text = get_book_text(sys.argv[1])
    number_of_words = get_num_words(book_text)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    print("--------- Character Count -------")
    char_freq = get_char_count(book_text)
    sorted_list = get_sorted_list(char_freq)
    for elem in sorted_list:
        if elem["char"].isalpha():
            print(f"{elem['char']}: {elem['num']}\n")
    print("============= END ===============")


main()
