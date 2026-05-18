"""
Завдання 1
1. Парсинг аргументів
2. Рекурсивне читання директорій
3. Копіювання файлів
4. Обробка винятків.
"""

import argparse
import shutil
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Сортування файлів за розширенням")
    parser.add_argument("source", help="шлях до вихідної директорії")
    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="шлях до директорії призначення (за замовчуванням 'dist')",
    )
    return parser.parse_args()


def read_folder(path, output):
    try:
        for item in path.iterdir():
            if item.is_dir():
                read_folder(item, output)
            else:
                copy_file(item, output)
    except Exception as e:
        print(f"Не вдалося прочитати {path}: {e}")


def copy_file(file, output):
    ext = file.suffix[1:]
    if not ext:
        return

    target_dir = output / ext

    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy(file, target_dir / file.name)
        print(f"{file} -> {target_dir / file.name}")
    except Exception as e:
        print(f"Не вдалося скопіювати {file}: {e}")


def main():
    args = parse_args()
    source = Path(args.source)
    destination = Path(args.destination)

    if not source.exists() or not source.is_dir():
        print(f"Папка {source} не існує або не є директорією")
        return

    destination.mkdir(parents=True, exist_ok=True)

    print(f"Копіюємо з {source} у {destination}")
    print("-" * 40)
    read_folder(source, destination)
    print("-" * 40)
    print("Готово!")


if __name__ == "__main__":
    main()
