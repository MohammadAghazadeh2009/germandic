from word import Word
from base import WordsList
from base import show_menu

def main():
    word_list = WordsList()

    while True:
        show_menu()

        choice = int(input("Which Operation Do You Want To Do?: "))

        if choice == 1:
            print("OK,Give Me the Informations To Add Your Word")
            word = input("Word?: ")
            meaning  = input("Meaning?: ")
            example = input("example: ")
            level = input("level: ")
            new_word = Word(word, meaning, example, level)
            word_list.add_word(new_word)

        elif choice == 2:
            word = input("Which Word?? ")
            word_list.remove_word(word)

        elif choice == 3:
            word_list.show_words()

        elif choice == 4:
            print("Tschüs!!!!")
            break

        else:
            print("Choose The Currect Option")

if __name__ == "__main__":
    main()