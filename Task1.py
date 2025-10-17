def total_salary(path: str) -> tuple[int, int]:
    """

    Calculates the total and average salary of people in file.

    Args:
        path (str): Path to file.

    Returns:
        tuple[int, int]: Total and average salary of people in file. If file can't be processed, returns tuple[-1, -1].

    """
    try:
        with open(path, "r") as file:
            salaries = []
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    _, salary = line.split(",")
                    salaries.append(float(salary))
                except ValueError:
                    print(f"Broken error: {line}")
            if not salaries:
                return 0, 0
            total = sum(salaries)
            average = total / len(salaries)
            return total, average
        
    except FileNotFoundError:
        print("File not found.")
        return -1, -1
    
    except Exception as e:
        print(e)
        return -1, -1



total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")