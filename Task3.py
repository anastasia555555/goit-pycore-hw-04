import sys
from pathlib import Path
from colorama import init, Fore

def show_directory_structure(directory: Path, indent: str = ""):

    """
    Displays the structure of a directory.

    Args:
        directory (Path): The directory to visualize.
        indent (str): Indentation prefix for nested directories (default "").

    Returns:
        None

        
    """

    if not directory.exists():
        print(Fore.LIGHTRED_EX + f"Directory '{directory}' not found.")
        return
    if not directory.is_dir():
        print(Fore.LIGHTRED_EX + f"'{directory}' is not a directory.")
        return

    print(indent + Fore.LIGHTBLUE_EX + str(directory.name) + "/")
    indent += f"    "

    for item in directory.iterdir():
        if item.is_dir():
            show_directory_structure(item, indent)
        else:
            print(indent + Fore.LIGHTGREEN_EX + item.name)

def main():
    
    init(autoreset=True)

    if len(sys.argv) < 2:
        print(Fore.LIGHTRED_EX + f"Command format:\n> python Task3.py /path/to/dir\n")
        return

    directory_path = Path(sys.argv[1])
    show_directory_structure(directory_path)


if __name__ == "__main__":
    main()