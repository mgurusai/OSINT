from modules.username_search import check_username
from modules.domain_lookup import domain_lookup
from modules.email_lookup import email_lookup

def main():
    while True:
        print("\n========= OSINT SCOUT =========")
        print("1. Username Search")
        print("2. Domain Lookup")
        print("3. Email Analysis")
        print("4. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            username = input("Enter Username: ")
            check_username(username)

        elif choice == "2":
            domain = input("Enter Domain: ")
            domain_lookup(domain)

        elif choice == "3":
            email = input("Enter Email: ")
            email_lookup(email)

        elif choice == "4":
            print("Exiting Tool...")
            break

        else:
            print("Invalid Choice")

if __name__ == "__main__":
    main()