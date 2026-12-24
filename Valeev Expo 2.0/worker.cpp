// worker.cpp
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::ifstream in("tasks.txt");
    if (!in.is_open()) {
        std::cerr << "[C++] Ошибка: не удалось открыть tasks.txt\n";
        return 1;
    }

    std::ofstream out("answers.txt");
    if (!out.is_open()) {
        std::cerr << "[C++] Ошибка: не удалось открыть answers.txt\n";
        return 1;
    }

    std::string line;
    int line_num = 0;
    while (std::getline(in, line)) {
        line_num++;
        if (line.empty()) continue;

        std::istringstream iss(line);
        long long a, b;
        char op;
        if (!(iss >> a >> op >> b)) {
            out << "ERROR: invalid task: " << line << "\n";
            continue;
        }

        long long result = 0;
        bool ok = true;
        switch (op) {
            case '+': result = a + b; break;
            case '-': result = a - b; break;
            case '*': result = a * b; break;
            default:  ok = false; break;
        }

        if (ok) {
            out << a << " " << op << " " << b << " = " << result << "\n";
        } else {
            out << "ERROR: unknown operator in: " << line << "\n";
        }
    }

    in.close();
    out.close();

    std::cout << "[C++] Обработано строк: " << line_num 
              << ". Результаты записаны в answers.txt\n";
    return 0;
}