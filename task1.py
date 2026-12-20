def calculate_salary_stats(file_path: str) -> tuple[float, float]:
    total = 0.0
    count = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 2:
                    raise ValueError(f"Некоректний формат рядка: {line!r}")

                salary = float(parts[1])
                total += salary
                count += 1

        if count == 0:
            return (0.0, 0.0)

        average = total / count
        return (total, average)

    except FileNotFoundError:
        print(f"Помилка: файл '{file_path}' не знайдено.")
        return (0.0, 0.0)
    except UnicodeDecodeError:
        print(f"Помилка: некоректне кодування файлу '{file_path}'.")
        return (0.0, 0.0)
    except ValueError as e:
        print(f"Помилка формату даних: {e}")
        return (0.0, 0.0)


# 
if __name__ == "__main__":
    total, average = calculate_salary_stats("test1.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")