def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    raise ValueError(f"Некоректний формат рядка: {line}")

                cat = {
                    "id": parts[0].strip(),
                    "name": parts[1].strip(),
                    "age": parts[2].strip(),
                }
                cats.append(cat)

        return cats

    except FileNotFoundError:
        print(f"Помилка: файл '{path}' не знайдено.")
        return []
    except UnicodeDecodeError:
        print(f"Помилка: некоректне кодування файлу '{path}'.")
        return []
    except ValueError as e:
        print(f"Помилка формату даних: {e}")
        return []


if __name__ == "__main__":
    cats_info = get_cats_info("cats_file.txt")
    for cat in cats_info:
        print(cat)