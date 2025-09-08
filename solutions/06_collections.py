def flatten(list_of_lists):
    out = []
    for sub in list_of_lists:
        out.extend(sub)
    return out

def top_student(grades: dict[str, list[float]]):
    best_name, best_avg = None, -1
    for name, scores in grades.items():
        if not scores: 
            avg = 0
        else:
            avg = sum(scores)/len(scores)
        if avg > best_avg:
            best_name, best_avg = name, avg
    return best_name, best_avg

def dedupe_order(seq):
    seen = set()
    out = []
    for x in seq:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out
