from functions.write_file import write_file


def run_tests():
    print("\n--- overwrite existing file ---")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    print("\n--- write new file in subdirectory ---")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    print("\n--- attempt outside working directory (should error) ---")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


if __name__ == "__main__":
    run_tests()

