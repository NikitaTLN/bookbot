from stats import count_words, count_characters, sort
import sys

def main(book_path):
    print("==========BOOKBOT==========")
    print(f"Analyzing book found at {book_path}...")
    print("==========WORD COUNT==========")
    num_words = count_words(book_path)
    print(f"Found {num_words} total words")
    print("==========CHARACTER COUNT==========")
    result = sort(book_path)
    for item in result:
        ch = item["char"]
        if not ch.isalpha():
            continue
        print(f"{ch}: {item['num']}")
    print("==========END==========")

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

main(sys.argv[1])
