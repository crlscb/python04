import sys
from typing import TextIO


def open_file(filename: str) -> TextIO | None:
    try:
        f = open(filename, "r")
        return f

    except FileNotFoundError as error:
        print(
            f"[STDERR] Error opening file '{filename}': {error}",
            file=sys.stderr
        )

    except PermissionError as error:
        print(
            f"[STDERR] Error opening file '{filename}': {error}",
            file=sys.stderr
        )

    return None


def transform_data(content: str) -> str:

    lines = content.splitlines()

    new_lines = []

    for line in lines:
        new_lines.append(line + "#")

    return "\n".join(new_lines) + "\n"


def save_file(filename: str, content: str) -> bool:

    try:
        with open(filename, "w") as f:
            f.write(content)
        return True

    except PermissionError as error:
        print(
            f"[STDERR] Error opening file '{filename}': {error}",
            file=sys.stderr
        )
        return False


if __name__ == '__main__':

    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>\n")

    else:
        print("=== Cyber Archives Recovery & Preservation ===")

        filename = sys.argv[1]

        print(f"Accessing file '{filename}'")
        file = open_file(filename)

        if file:
            print("---\n")
            content = file.read()
            print(content)
            print("---")
            file.close()
            print(f"File '{filename}' closed.\n")

            transformed = transform_data(content)
            print("Transform data:")
            print("---\n")
            print(transformed, "\n")
            print("---")
            print("Enter new file name (or empty): ", end="")
            sys.stdout.flush()
            input_filename = sys.stdin.readline().strip()

            if not input_filename:
                print("Not saving data.")

            else:
                print(f"Saving data to '{input_filename}'")
                saved = save_file(input_filename, transformed)

                if saved:
                    print(f"Data saved in file '{input_filename}'")
                else:
                    print("Data not saved.")
