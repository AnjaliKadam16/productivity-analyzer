from utils import extract_keywords

def classify_task(task):
    task = task.lower()

    if "study" in task or "read" in task:
        return "Learning"
    elif "code" in task or "project" in task:
        return "Development"
    elif "exercise" in task:
        return "Health"
    else:
        return "General"

def productivity_score(time, category):
    base = 50

    if category == "Learning":
        base += 20
    elif category == "Development":
        base += 30

    score = min(100, base + (time // 10))
    return score

def analyze_task(task, time):
    keywords = extract_keywords(task)
    category = classify_task(task)
    score = productivity_score(time, category)

    return {
        "task": task,
        "keywords": keywords,
        "category": category,
        "time": time,
        "score": score
    }