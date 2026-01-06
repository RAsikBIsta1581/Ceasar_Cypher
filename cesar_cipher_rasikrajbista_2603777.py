"""
Author: Rasik Raj Bista
Student ID: 2603777
"""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def welcome():
    print("========Welcome to the Caesar Cipher========")
    print("This program encrypts and decrypts text with the Caesar Cipher.")


def enter_message():
    mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()
    while mode not in ("e", "d"):
        print("Invalid Mode")
        mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()

    message = input("What message would you like to process: ").upper()

    while True:
        try:
            shift = int(input("What is the shift number: "))
            if 0 <= shift <= 25:
                return mode, message, shift
            print("Invalid Shift")
        except ValueError:
            print("Invalid Shift")


def encrypt(message, shift):
    result = ""
    for char in message:
        if char in ALPHABET:
            result += ALPHABET[(ALPHABET.index(char) + shift) % 26]
        else:
            result += char
    return result


def decrypt(message, shift):
    result = ""
    for char in message:
        if char in ALPHABET:
            result += ALPHABET[(ALPHABET.index(char) - shift) % 26]
        else:
            result += char
    return result


def is_file(filename):
    try:
        with open(filename, "r", encoding="utf-8"):
            return True
    except FileNotFoundError:
        return False


def process_file(filename, mode, shift):
    results = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip().upper()
            if mode == "e":
                results.append(encrypt(line, shift))
            else:
                results.append(decrypt(line, shift))
    return results


def write_messages(messages):
    with open("results.txt", "w", encoding="utf-8") as file:
        for message in messages:
            file.write(message + "\n")


def message_or_file():
    mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()
    while mode not in ("e", "d"):
        print("Invalid Mode")
        mode = input("Would you like to encrypt (e) or decrypt (d): ").lower()

    source = input("Would you like to read from a file (f) or the console (c)? ").lower()
    while source not in ("f", "c"):
        print("Invalid Choice")
        source = input(
            "Would you like to read from a file (f) or the console (c)? "
        ).lower()

    while True:
        try:
            shift = int(input("What is the shift number: "))
            if 0 <= shift <= 25:
                break
            print("Invalid Shift")
        except ValueError:
            print("Invalid Shift")

    if source == "c":
        message = input("What message would you like to process: ").upper()
        return mode, message, None, shift

    filename = input("Enter a filename: ")
    while not is_file(filename):
        print("Invalid Filename")
        filename = input("Enter a filename: ")

    return mode, None, filename, shift


def main():
    welcome()

    while True:
        mode, message, filename, shift = message_or_file()

        if message is not None:
            if mode == "e":
                print(encrypt(message, shift))
            else:
                print(decrypt(message, shift))

        if filename is not None:
            write_messages(process_file(filename, mode, shift))
            print("Output written to results.txt")

        choice = input(
            "Would you like to encrypt or decrypt another message? (y/n): "
        ).lower()
        while choice not in ("y", "n"):
            choice = input(
                "Would you like to encrypt or decrypt another message? (y/n): "
            ).lower()

        if choice == "n":
            print("Thanks for using the program, goodbye!")
            break


main()
