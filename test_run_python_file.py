from functions.run_python_file import run_python_file


def run_tests():
    print("\n--- run main.py (usage) ---")
    print(run_python_file("calculator", "main.py"))

    print("\n--- run main.py with args ---")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\n--- run tests.py ---")
    print(run_python_file("calculator", "tests.py"))

    print("\n--- attempt path escape (should error) ---")
    print(run_python_file("calculator", "../main.py"))

    print("\n--- nonexistent file (should error) ---")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\n--- non-python file (should error) ---")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    run_tests()

