import sys
from logstats import count_levels, top_errors, format_report

def main():
    filename = sys.stdin.readline().strip()
    if not filename:
        return

    try:
        with open(filename, encoding="utf-8") as f:
            counts = count_levels(f)
    except FileNotFoundError:
        return

    total_parsed = sum(v for k, v in counts.items() if k != "BROKEN")
    total_errors = counts.get("ERROR", 0)
    total_broken = counts.get("BROKEN", 0)

    print(total_parsed)
    print(total_errors)
    print(total_broken)

    try:
        with open(filename, encoding="utf-8") as f:
            errors = top_errors(f, 3)
    except FileNotFoundError:
        return

    # Добавляем нули для уровней, которых не было, чтобы отчет был полным
    full_counts = {"DEBUG": 0, "INFO": 0, "WARNING": 0, "ERROR": 0, "BROKEN": 0}
    full_counts.update(counts)

    report = format_report(full_counts, errors)
    
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)

if __name__ == "__main__":
    main()