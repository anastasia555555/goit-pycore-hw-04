def get_cats_info(path: str) -> list:
    """
    Parses information about cats from file.

    Args:
        path (str): Path to file.

    Returns:
        list: A list containing id, name and age of cats from file. If file can't be processed, returns empty list.


    """
    cats = []
    try:
        with open(path, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cats.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    print(f"Broken line: {line}")
        return cats
    except FileNotFoundError:
        print("File not found.")
        return []
    except Exception as e:
        print(e)
        return []


cats_info = get_cats_info("cats_file.txt")
print(cats_info)