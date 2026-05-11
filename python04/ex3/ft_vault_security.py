
def secure_archive(
                   filename: str,
                   mode: str = "r",
                   content: str = ""
                   ) -> tuple[bool, str]:

    if mode == "r":
        try:
            with open(filename, "r") as f:
                return (True, f.read())

        except FileNotFoundError as error:
            return (False, str(error))
        except PermissionError as error:
            return (False, str(error))

    elif mode == "w":
        try:
            with open(filename, "w") as f:
                f.write(content)

            return (True, "Content succesfully written to file")
        except FileNotFoundError as error:
            return (False, str(error))
        except PermissionError as error:
            return (False, str(error))

    return (False, "Invalid mode")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow"))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("true.txt")
    print(result)
    print()

    if result[0]:
        content = result[1]

        print("Using 'secure_archive' to write previous content to a new file")
        print(
            secure_archive(
                "new_true.txt",
                "w",
                content
            )
        )
