""" Программа для работы с матрицами """
import random


def input_number(message, minimum=1):
    """ Ввод целого числа с проверкой """
    while True:
        try:
            number = int(input(message))

            if number < minimum:
                print(f"Число должно быть не меньше {minimum}.")
                continue

            return number

        except ValueError:
            print("Ошибка! Введите целое число.")


def input_size():
    """ Ввод размера массива """
    width = input_number("Введите ширину массива: ")
    height = input_number("Введите высоту массива: ")

    return width, height


def create_manual(width, height):
    """ Создание массива вручную """
    matrix = []

    for i in range(height):
        row = []

        for j in range(width):
            value = input_number(
                f"Введите элемент [{i}][{j}]: ",
                minimum=-10**18
            )
            row.append(value)

        matrix.append(row)

    return matrix


def create_random(width, height):
    """ Создание случайного массива """
    matrix = []

    for i in range(height):
        row = []

        for j in range(width):
            row.append(random.randint(0, 100))

        matrix.append(row)

    return matrix


def show_matrix(matrix):
    """ Вывод массива """
    if matrix is None:
        print("Массив еще не создан.")
        return

    print("\nВаш массив:")

    for row in matrix:
        for element in row:
            print(f"{element:5}", end="")
        print()


def sum_odd_indices(matrix):
    """ Функция 1: сумма элементов с двумя нечетными индексами """
    total = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if i % 2 != 0 and j % 2 != 0:
                total += matrix[i][j]

    return total


def diagonal_operations(matrix):
    """ Функция 2: сумма побочной диагонали и произведение элементов главной диагонали """
    height = len(matrix)
    width = len(matrix[0])

    main_diagonal = 1
    secondary_sum = 0

    size = min(height, width)

    for i in range(size):
        main_diagonal *= matrix[i][i]
        secondary_sum += matrix[i][width - 1 - i]

    return secondary_sum, main_diagonal


def count_positive_above_diagonal(matrix):
    """ Функция 3: положительные элементы, расположенные выше главной диагонали """
    count = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if j > i and matrix[i][j] > 0:
                count += 1

    return count


def find_max_row(matrix):
    """ Функция 4: строка с наибольшей суммой элементов """
    max_sum = sum(matrix[0])
    max_index = 0

    for i in range(1, len(matrix)):
        current_sum = sum(matrix[i])

        if current_sum > max_sum:
            max_sum = current_sum
            max_index = i

    return max_index, max_sum


def replace_elements(matrix):
    """ Функция 5: замена элементов, меньших суммы элементов первой строки """
    first_row_sum = sum(matrix[0])

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] < first_row_sum:
                matrix[i][j] = first_row_sum

    return first_row_sum


def main():
    """ Точка входа в программу. Главное меню """
    print("Практическая работа.")


if __name__ == '__main__':
    main()
