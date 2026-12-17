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


def create_menu(width, height):
    """ Меню создания массива """
    while True:
        print("\n========== СОЗДАНИЕ МАССИВА ==========")
        print("1. Ручной ввод")
        print("2. Автоматическое заполнение")
        print("3. Назад")

        choice = input("Выберите пункт: ")

        if choice == "1":
            return create_manual(width, height)

        elif choice == "2":
            return create_random(width, height)

        elif choice == "3":
            return None

        else:
            print("Неверный пункт меню.")


def functions_menu(matrix):
    """ Меню выполнения функций """
    while True:
        print("\n========== ФУНКЦИИ ==========")
        print("1. Сумма элементов с двумя нечетными индексами")
        print("2. Сумма побочной диагонали и произведение главной")
        print("3. Количество положительных элементов выше главной диагонали")
        print("4. Строка с наибольшей суммой элементов")
        print("5. Замена элементов, меньших суммы первой строки")
        print("6. Назад")

        choice = input("Выберите функцию: ")

        if choice == "1":
            print("Результат:", sum_odd_indices(matrix))

        elif choice == "2":
            secondary, main_diagonal = diagonal_operations(matrix)
            print("Сумма побочной диагонали:", secondary)
            print("Произведение главной диагонали:", main_diagonal)

        elif choice == "3":
            result = count_positive_above_diagonal(matrix)
            print("Количество положительных элементов:", result)

        elif choice == "4":
            index, result = find_max_row(matrix)
            print(f"Строка №{index + 1}")
            print("Сумма элементов:", result)

        elif choice == "5":
            result = replace_elements(matrix)
            print("Сумма первой строки:", result)
            print("Массив после замены:")
            show_matrix(matrix)

        elif choice == "6":
            break

        else:
            print("Неверный пункт меню.")


def main():
    """ Точка входа в программу. Главное меню """
    matrix = None
    width = 0
    height = 0

    while True:
        print("\n========== ГЛАВНОЕ МЕНЮ ==========")
        print("1. Ввести размер массива")
        print("2. Создать массив")
        print("3. Просмотреть массив")
        print("4. Выполнить функции")
        print("5. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            width, height = input_size()
            matrix = None
            print("Размер массива сохранен.")

        elif choice == "2":
            if width == 0 or height == 0:
                print("Сначала необходимо ввести размер массива.")
            else:
                new_matrix = create_menu(width, height)

                if new_matrix is not None:
                    matrix = new_matrix
                    print("Массив успешно создан.")

        elif choice == "3":
            show_matrix(matrix)

        elif choice == "4":
            if matrix is None:
                print("Сначала необходимо создать массив.")
            else:
                functions_menu(matrix)

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Неверный пункт меню.")


if __name__ == '__main__':
    main()
