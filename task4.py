from __future__ import annotations
from typing import Callable, Dict, List, Tuple

# ---------- утиліти ----------

def parse_input(user_input: str) -> Tuple[str, List[str]]:
    """Розбирає введений рядок на команду та аргументи."""
    if not user_input.strip():
        return "", []
    cmd, *args = user_input.split()
    return cmd.strip().lower(), args


def help_message() -> str:
    return (
        "Commands:\n"
        "hello                    - Greet\n"
        "add [name] [phone]       - Add new contact\n"
        "change [name] [phone]    - Change existing phone\n"
        "phone [name]             - Show phone by name\n"
        "all                      - Show all contacts\n"
        "help / ?                 - Show this help\n"
        "exit / close             - Exit program"
    )

# ---------- декоратор ----------

def input_error(func: Callable) -> Callable:
    """
    Обробляє помилки користувача у функціях-обробниках:
    - KeyError: контакту немає
    - ValueError, IndexError: некоректні або відсутні аргументи
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "This contact does not exist. Try again."
        except (ValueError, IndexError):
            return "Give me name and phone please."
    return inner

# ---------- команди ----------

@input_error
def add_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """add [name] [phone] — додає контакт."""
    name, phone = args[0], args[1]          # IndexError якщо не вистачає
    if not phone.isdigit():                 # ValueError для недійсного телефону
        raise ValueError("phone must be digits only")
    contacts[name] = phone
    return f"Contact added: {name} {phone}"

@input_error
def change_contact(args: List[str], contacts: Dict[str, str]) -> str:
    """change [name] [phone] — змінює номер."""
    name, phone = args[0], args[1]
    if name not in contacts:                # KeyError якщо контакту немає
        raise KeyError(name)
    if not phone.isdigit():
        raise ValueError("phone must be digits only")
    contacts[name] = phone
    return f"Contact updated: {name} {phone}"

@input_error
def show_phone(args: List[str], contacts: Dict[str, str]) -> str:
    """phone [name] — показує номер."""
    name = args[0]
    if name not in contacts:
        raise KeyError(name)
    return f"{name}: {contacts[name]}"

def show_all(contacts: Dict[str, str]) -> str:
    """all — показує всі контакти."""
    if not contacts:
        return "No contacts saved yet."
    lines = ["All contacts:"]
    for name, phone in contacts.items():
        lines.append(f"{name}: {phone}")
    return "\n".join(lines)

# ---------- головний цикл ----------

def main() -> None:
    contacts: Dict[str, str] = {}
    print("Hello! I am your assistant bot. Type 'help' for commands.")

    while True:
        command, args = parse_input(input("\nEnter a command: "))

        # help на порожній ввід / '?' / 'help'
        if command in ("", "help", "?"):
            print(help_message())
            continue

        if command in ("close", "exit"):
            print("Goodbye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Unknown command. Type 'help' to see available commands.")

if __name__ == "__main__":
    main()