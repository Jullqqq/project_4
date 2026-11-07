""" Программа для работы с матрицами """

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


def main():
    """ Точка входа в программу. Главное меню """
    print("Практическая работа.")


if __name__ == '__main__':
    main()
