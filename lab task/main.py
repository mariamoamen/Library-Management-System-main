from library import (
    Book,
    BookNotAvailableError,
    BookNotFoundError,
    DuplicateEntryError,
    Library,
    Member,
    MemberNotFoundError,
    load_library,
    save_library,
)

DATA_FILE = "library.json"

def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if len(value) > 0:
            return value 
        print("you cannot leave this field empty!")

def print_menu():
    print(
        """
1. Add book
2. Remove book
3. Add member
4. Search books
5. List all books
6. Borrow book
7. Return book
8. Save library
9. Exit
"""
    )


def main():
    library = Library()
    load_library(library, DATA_FILE)

    while True:
        print_menu()
        choice = input("Choose an option: ")

        try:
            if choice == "1":
                title = get_non_empty_input("Title: ")
                author = get_non_empty_input("Author: ")
                isbn = get_non_empty_input("ISBN: ")
                library.add_book(Book(title, author, isbn))

            elif choice == "2":
                isbn = input("ISBN to remove: ").strip()
                library.remove_book(isbn)

            elif choice == "3":
                name = input("Member name: ").strip()
                member_id = input("Member ID: ").strip()
                library.add_member(Member(name, member_id))

            elif choice == "4":
                keyword = input("Search keyword: ").strip()
                results = library.search_books(keyword)
                for book in results:
                    print("-", book)

            elif choice == "5":
                for book in library.list_books():
                    print("-", book)

            elif choice == "6":
                member_id = input("Member ID: ").strip()
                isbn = input("ISBN: ").strip()
                library.borrow_book(member_id, isbn)

            elif choice == "7":
                member_id = input("Member ID: ").strip()
                isbn = input("ISBN: ").strip()
                library.return_book(member_id, isbn)

            elif choice == "8":
                save_library(library, DATA_FILE)
                print("Library saved.")

            elif choice == "9":
                save_library(library, DATA_FILE)
                print("Goodbye!")
                break

            else:
                print("Invalid option, please choose 1–9.")

        except (
            BookNotFoundError,
            MemberNotFoundError,
            BookNotAvailableError,
            DuplicateEntryError,
            ValueError,
            Exception,
        ) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()