from functions.run_python_file import run_python_file


def test() -> None:
    # print("Result running \"main.py\"")
    print(run_python_file("calculator", "main.py"))

    # print("Result running \"main.py\" with arg \"[\"3 + 5\"]\"")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    # print("Result running \"tests.py\"")
    print(run_python_file("calculator", "tests.py"))

    # print("Result running \"../main.py\"")
    print(run_python_file("calculator", "../main.py"))

    # print("Result running \"nonexistent.py\"")
    print(run_python_file("calculator", "nonexistent.py"))

    # print("Result running \"lorem.txt\"")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    test()
