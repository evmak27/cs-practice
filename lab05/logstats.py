def parse_event(line: str) -> dict:
    parts = line.strip().split(" ", 2)
    if len(parts) != 3:
        raise ValueError("Неверный формат строки")
    
    time, level, message = parts
    if level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
        raise ValueError("Неизвестный уровень")
        
    return {"time": time, "level": level, "message": message}

def count_levels(lines) -> dict:
    counts = {"DEBUG": 0, "INFO": 0, "WARNING": 0, "ERROR": 0, "BROKEN": 0}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
            counts[event["level"]] += 1
        except ValueError:
            counts["BROKEN"] += 1
    return counts

def top_errors(lines, n: int) -> list:
    errors = {}
    for line in lines:
        if not line.strip():
            continue
        try:
            event = parse_event(line)
            if event["level"] == "ERROR":
                msg = event["message"]
                errors[msg] = errors.get(msg, 0) + 1
        except ValueError:
            pass
            
    # Сортируем по убыванию количества, затем по алфавиту
    sorted_errors = sorted(errors.items(), key=lambda x: (-x[1], x[0]))
    return [[msg, count] for msg, count in sorted_errors[:n]]

def format_report(counts: dict, errors: list) -> str:
    lines = ["Отчет по журналу:", ""]
    
    # Выводим уровни по алфавиту
    for level in sorted(counts.keys()):
        lines.append(f"{level}: {counts[level]}")
        
    lines.append("")
    lines.append("Частые ошибки:")
    
    if not errors:
        lines.append("- нет")
    else:
        for msg, count in errors:
            lines.append(f"- {msg} — {count}")
            
    return "\n".join(lines) + "\n"