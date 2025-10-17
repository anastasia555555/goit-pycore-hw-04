def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args, contacts):
    if len(args) != 2:
        return "Enter name and phone number."
    name, phone = args
    contacts[name] = phone
    return f"Contact \"{name}: {phone}\" added."


def change_contact(args, contacts):
    if len(args) != 2:
        return "Enter name and new phone number."
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact \"{name}: {phone}\" updated."
    else:
        return "Contact \"{name}: {phone}\" not found."


def show_phone(args, contacts):
    if len(args) != 1:
        return "Enter contact name."
    name = args[0]
    return contacts.get(name, "Contact \"{name}\" not found.")


def show_all(contacts):
    if not contacts:
        return "No contacts saved."
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])


def main():
    """
    
    Chat bot for phone book-keeping.

    """
    contacts = {}
    print("Welcome to the assistant bot!")
    print("Available commands:\nhello\nadd\nchange\nshow\nall\n")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "show":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()