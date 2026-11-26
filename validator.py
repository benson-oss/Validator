from colorama import Fore

emails = []

def validator(address):
    at = address.find("@")
    dot = address.rfind(".")

    if at == -1 or dot == -1 or at > dot:
        print("Invalid email")
    else:
        print("Valid email")
        emails.append(address)

def get_emails():
    if not emails:
        print("No emails saved.")
    else:
        for mail in emails:
            print(mail)

while True:
    print(Fore.CYAN + "_____________EMAIL VALIDATOR_________________")
    print("|1: Execute                                  |")
    print("|2: View mails                               |")
    print("|3: Exit                                     |")
    print("_____________________________________________")

    choice = input("Enter choice: ")

    if choice == "1":
        print("⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉")
        x = input("Enter your email address: ")
        validator(x)
        print("⌊______________________________________⌋")

    elif choice == "2":
        print("⌈‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾⌉")
        get_emails()
        print("⌊______________________________________⌋")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")