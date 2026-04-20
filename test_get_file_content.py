from functions.get_file_content import get_file_content

def test_get_file_content():
    contents = get_file_content("calculator", "lorem.txt")
    print(len(contents))
    print("--------------------")
    print(contents[-51:])
    print("--------------------")
    print(get_file_content("calculator", "main.py"))
    print("--------------------")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("--------------------")
    print(get_file_content("calculator", "/bin/cat"))
    print("--------------------")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

test_get_file_content()