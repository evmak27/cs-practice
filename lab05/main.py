import sys
from logstats import count_levels, top_errors, format_report

def main():
    # Читаем имя файла из первой строки ввода
    filename = sys.stdin.readline().strip()
    if not filename:
        return

    # Первый проход: считаем уровни
    try:
        with open(filename, encoding="utf-8") as f:
            counts = count_levels(f)
    except FileNotFoundError:
        return

    # Считаем итоговые цифры для вывода
    total_parsed = sum(v for k, v in counts.items() if k != "BROKEN")
    total_errors = counts.get("ERROR", 0)
    total_broken = counts.get("BROKEN", 0)

    # Выводим три числа
    print(total_parsed)
    print(total_errors)
    print(total_broken)

    # Второй проход: ищем топ ошибок
    try:
        with open(filename, encoding="utf-8") as f:
            errors = top_errors(f, 3)
    except FileNotFoundError:
        return

    # Формируем и записываем отчет
    report = format_report(counts, errors)
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)

if __name__ == "__main__":
    main()