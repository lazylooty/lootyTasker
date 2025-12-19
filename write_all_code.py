import os
from pathlib import Path

def is_binary(filepath: Path) -> bool:
    try:
        with filepath.open("rb") as f:
            return b"\0" in f.read(8192)
    except:
        return True


def merge_files_recursive(source_dir: str, output_path: str):
    source_dir = Path(source_dir).resolve()
    output_file = Path(output_path).resolve()

    if not source_dir.exists() or not source_dir.is_dir():
        raise ValueError(f"Папка не найдена: {source_dir}")

    # Если указана директория — создаём файл внутри неё автоматически
    if output_file.exists() and output_file.is_dir():
        output_file = output_file / "merged.txt"
    elif not output_file.suffix:  
        # пользователь ввёл путь без расширения → считаем это директорией
        output_file = output_file / "merged.txt"

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as out:
        for file in sorted(source_dir.rglob("*")):
            if file.is_file():
                relative = file.relative_to(source_dir)
                print(f"Читаю: {relative}")

                out.write(f"=== {relative} ===\n")

                if is_binary(file):
                    out.write("[Бинарный файл — пропущен]\n\n")
                    continue

                try:
                    text = file.read_text(encoding="utf-8")
                except:
                    out.write("[Ошибка чтения]\n\n")
                    continue

                out.write(text)
                out.write("\n\n")

    print(f"Готово. Итоговый файл: {output_file}")


if __name__ == "__main__":
    output_path = input("Куда сохранить итоговый файл? ").strip()
    source_path = input("Откуда собирать файлы? (Enter = текущая папка) ").strip() or "."

    merge_files_recursive(source_path, output_path)
