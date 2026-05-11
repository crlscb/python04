import sys
from typing import TextIO


def open_file(filename: str) -> TextIO | None:
    try:
        f = open(filename, "r")
        return f

    except FileNotFoundError as error:
        print(f"Error opening file {filename}: {error}\n")

    except PermissionError as error:
        print(f"Error opening file {filename}: {error}\n")

    return None


if __name__ == '__main__':

    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>\n")

    else:
        print("=== Cyber Archives Recovery ===")

        filename = sys.argv[1]

        print(f"Accessing file '{filename}'")
        file = open_file(filename)

        if file:
            print("---\n")
            print(file.read())
            print("---")
            file.close()
            print(f"File '{filename}' closed.")
