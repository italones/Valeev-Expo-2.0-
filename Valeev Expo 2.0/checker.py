# checker.py
def parse_task(line):
    a, op, b = line.split()
    return int(a), op, int(b)

def calc_python(a, op, b):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    raise ValueError(f"Unknown op: {op}")

def main():
    with open("tasks.txt", "r", encoding="utf-8") as f:
        tasks = [l.strip() for l in f if l.strip()]

    with open("answers.txt", "r", encoding="utf-8") as f:
        answers = [l.strip() for l in f if l.strip()]

    print(f"[Python] Заданий: {len(tasks)}, ответов: {len(answers)}")
    print("-" * 60)

    all_ok = True
    for i, task in enumerate(tasks):
        a, op, b = parse_task(task)
        py_res = calc_python(a, op, b)

        if i >= len(answers):
            print(f"❌ Нет ответа для: {task}")
            all_ok = False
            continue

        ans_line = answers[i]
        # Ожидаем формат: "2 + 3 = 5"
        parts = ans_line.split('=')
        if len(parts) != 2:
            print(f"❌ Некорректный ответ: {ans_line}")
            all_ok = False
            continue

        cpp_res = int(parts[1].strip())
        match = (cpp_res == py_res)

        status = "✅" if match else "❌"
        print(f"{status} Задание: {task:>8} | C++: {cpp_res:>5} | Python: {py_res:>5} | {'OK' if match else 'MISMATCH'}")
        if not match:
            all_ok = False

    print("-" * 60)
    if all_ok and len(answers) == len(tasks):
        print("✅ Все задания выполнены корректно.")
    else:
        print("❌ Есть расхождения или нехватка ответов.")

if __name__ == "__main__":
    main()  