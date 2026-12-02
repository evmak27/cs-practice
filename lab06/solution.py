def count_by_extension(paths):
    result = {}
    for path in paths:
        filename = path.split('/')[-1]
        if '.' in filename:
            ext = filename.split('.')[-1].lower()
        else:
            ext = ""
        result[ext] = result.get(ext, 0) + 1
    return result

def deepest_path(paths):
    if not paths:
        return ""
    sorted_paths = sorted(paths)
    max_depth = -1
    best_path = ""
    
    for path in sorted_paths:
        depth = path.count('/')
        if depth > max_depth:
            max_depth = depth
            best_path = path
    return best_path

def human_size(n_bytes):
    if n_bytes < 1024:
        return f"{n_bytes} Б"
    
    units = ["КБ", "МБ", "ГБ", "ТБ"]
    size = n_bytes
    
    for unit in units:
        size /= 1024.0
        if size < 1024.0 or unit == units[-1]:
            return f"{size:.1f} {unit}"


