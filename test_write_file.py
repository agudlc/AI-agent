from functions.write_file import write_file

def test_write_file():
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print("-------------------")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print("-----------------")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

test_write_file()