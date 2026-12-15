#include <iostream>

/*
 * Пример вызова:
 *     int s = sumThree(2, 5, 10);  // s == 17
 */
int sumThree(int a, int b, int c) {
    return a + b + c;
}

/*
 *
 * Пример вызова:
 *     double avg = averageThree(2, 5, 10);  // avg ≈ 5.666667
 */
double averageThree(int a, int b, int c) {
    // Приводим сумму к double, чтобы деление было вещественным
    return static_cast<double>(a + b + c) / 3.0;
}

int main() {
    int x = 2;
    int y = 5;
    int z = 10;

    int total = sumThree(x, y, z);
    double avg = averageThree(x, y, z);

    std::cout << "Сумма: " << total << "\n";
    std::cout << "Среднее: " << avg << "\n";

    return 0;
}
