# producer.py
import random

def generate_tasks(filename="tasks.txt", count=10):
    ops = ['+', '-', '*']
    tasks = []
    for _ in range(count):
        a = random.randint(1, 20)
        b = random.randint(1, 20)
        op = random.choice(ops)
        tasks.append(f"{a} {op} {b}")
    
    with open(filename, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(t + "\n")
    
    print(f"[Python] Создано {count} заданий в файле {filename}:")
    for t in tasks:
        print("  ", t)

if __name__ == "__main__":
    generate_tasks()