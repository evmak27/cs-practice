import json

def _cast_value(val_str):
    val_str = val_str.strip()
    if val_str.lower() in ('true', 'yes'):
        return True
    if val_str.lower() in ('false', 'no'):
        return False
    try:
        return int(val_str)
    except ValueError:
        pass
    try:
        return float(val_str)
    except ValueError:
        pass
    return val_str

def csv_to_records(text):
    lines = [line for line in text.strip().split('\n') if line.strip()]
    if not lines:
        return []
    headers = lines[0].split(',')
    result = []
    for line in lines[1:]:
        values = line.split(',')
        result.append(dict(zip(headers, values)))
    return result

def parse_settings(lines):
    result = {}
    current_list = None
    for line in lines:
        clean_line = line.split('#')[0].strip()
        if not clean_line:
            continue
        if clean_line.startswith('- '):
            if current_list is not None:
                current_list.append(_cast_value(clean_line[2:]))
        elif ':' in clean_line:
            key, val_str = clean_line.split(':', 1)
            key = key.strip()
            val_str = val_str.strip()
            if not val_str:
                current_list = []
                result[key] = current_list
            else:
                current_list = None
                result[key] = _cast_value(val_str)
    return result

def merge_by_key(rows, extra, key='id'):
    result = []
    for row in rows:
        new_row = row.copy()
        row_key = str(new_row.get(key))
        if row_key in extra:
            for k, v in extra[row_key].items():
                if k not in new_row:
                    new_row[k] = v
        result.append(new_row)
    return result

def records_to_json(records):
    return json.dumps(records, sort_keys=True, indent=2, ensure_ascii=False)