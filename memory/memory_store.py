import json

MEMORY_FILE = "memory.json"

def save_memory(question, answer):

    try:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append({
        "question": question,
        "answer": answer
    })

    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)