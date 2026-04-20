from functions.run_python_file import run_python_file

def test_run_python_file():
    print(run_python_file("calculator", "main.py"))
    print("---------------------")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("---------------------")
    print(run_python_file("calculator", "tests.py"))
    print("---------------------")
    print(run_python_file("calculator", "../main.py"))
    print("---------------------")
    print(run_python_file("calculator", "nonexistent.py"))
    print("---------------------")
    print(run_python_file("calculator", "lorem.txt"))

test_run_python_file()