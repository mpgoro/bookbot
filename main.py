import sys
from stats import count_words
from stats import count_characters
from stats import sort_characters



def get_book_text(filepath):
    with open(filepath) as f:
        contents = f.read()
    return contents



def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    book = get_book_text(file_path)
    number_of_words = count_words(book)
    

    character_numbers = count_characters(book)
    sorted_list = sort_characters(character_numbers)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {number_of_words} total words")
    print("--------- Character Count -------")
    for key_list in sorted_list:
        if key_list["char"].isalpha():
            print(f"{key_list["char"]}: {key_list["num"]}")
    print("============= END ===============")

main()