from pathlib import Path


def create_file(user_input):

    directory = user_input[0]
    filename = user_input[1]
    file_path = Path(directory) / f"{filename}.dsu"
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.touch(exist_ok=True)
    print(f"{filename} has been created")
    return None

def delete_file():
    name = input("Enter file name: ")
    FILE = Path(f"{name}.dsu")
    FILE.remove("w")
    print(f"file named {name} has been deleted")
    return None

def read_file():
    pass



def run():
    ans = " "
    while ans[0].lower() != "q":
        ans = input('Enter a command (q to quit): ').split()
        if ans[0] == "C":
            create_file(ans[1:])
        elif ans[0] == "D":
            delete_file()
        elif ans[0] == "R":
            read_file()



if __name__ == "__main__":
    run()
    print("Goodbye")
    