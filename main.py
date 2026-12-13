"""
Модуль для создания и обработки двумерных целочисленных массивов (матриц).
"""

import random
from collections import Counter

Matrix = list[list[int]]


def print_matrix(matrix: Matrix) -> None:
    """Выводит матрицу на экран с выравниванием столбцов."""
    if not matrix or not matrix[0]:
        print('Матрица пуста.')
        return
    max_width = max(len(str(elem)) for row in matrix for elem in row)
    for row in matrix:
        print('  ' + ' '.join(f'{elem:>{max_width}}' for elem in row))
    print()


def get_matrix_size() -> tuple[int, int]:
    """Запрашивает у пользователя размеры матрицы. Возвращает (0, 0) при ошибке."""
    try:
        rows = int(input('Введите количество строк (высота): '))
        cols = int(input('Введите количество столбцов (ширина): '))
        if rows <= 0 or cols <= 0:
            print(' [!] Размеры должны быть положительными целыми числами.')
            return 0, 0
        return rows, cols
    except ValueError:
        print(' [!] Ошибка ввода. Введите целые числа.')
        return 0, 0


def create_matrix_manual(rows: int, cols: int) -> Matrix:
    """Создаёт матрицу путём ручного ввода элементов с клавиатуры."""
    matrix: Matrix = []
    print('Введите элементы массива:')
    for i in range(rows):
        row: list[int] = []
        for j in range(cols):
            while True:
                try:
                    val = int(input(f'Элемент [{i + 1}][{j + 1}]: '))
                    row.append(val)
                    break
                except ValueError:
                    print(' [!] Ошибка. Введите целое число.')
        matrix.append(row)
    return matrix


def create_matrix_random(rows: int, cols: int) -> Matrix:
    """Создаёт матрицу, заполненную случайными числами в заданном диапазоне."""
    try:
        low = int(input('Введите минимальное значение (по умолчанию 0): ') or 0)
        high = int(input('Введите максимальное значение (по умолчанию 100): ') or 100)
        if low > high:
            low, high = high, low
            print(f' [*] Границы поменяны местами: [{low}; {high}].')
    except ValueError:
        print(' [!] Некорректные границы, используется диапазон [0; 100].')
        low, high = 0, 100

    return [[random.randint(low, high) for _ in range(cols)] for _ in range(rows)]


def save_matrix_to_file(matrix: Matrix, filename: str = 'matrix_output.txt') -> None:
    """Сохраняет текущую матрицу в текстовый файл."""
    if not matrix or not matrix[0]:
        print(' [!] Нечего сохранять: матрица пуста.')
        return
    max_width = max(len(str(elem)) for row in matrix for elem in row)
    with open(filename, 'w', encoding='utf-8') as file:
        for row in matrix:
            file.write(' '.join(f'{elem:>{max_width}}' for elem in row) + '\n')
    print(f' [*] Матрица успешно сохранена в файл "{filename}".')


def task5(matrix: Matrix) -> None:
    """Выводит элементы массива, кратные 5 (исключая 0), и их номера строк/столбцов."""
    print('Элементы, кратные 5, и их позиции (строка, столбец):')
    found = False
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val % 5 == 0 and val != 0:
                print(f'  * Элемент {val} -> строка {i + 1}, столбец {j + 1}')
                found = True
    if not found:
        print('  Таких элементов нет.')


def task17(matrix: Matrix) -> Matrix:
    """№17: Упорядочивает по возрастанию элементы каждого столбца матрицы."""
    if not matrix:
        return matrix
    rows, cols = len(matrix), len(matrix[0])
    for j in range(cols):
        sorted_col = sorted(matrix[i][j] for i in range(rows))
        for i in range(rows):
            matrix[i][j] = sorted_col[i]
    return matrix


def task24(matrix: Matrix) -> tuple[int, int, int]:
    """№24: Находит максимальный элемент, а также индекс его строки и столбца."""
    max_val = matrix[0][0]
    max_row, max_col = 0, 0
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val > max_val:
                max_val, max_row, max_col = val, i, j
    return max_val, max_row, max_col


def task28(matrix: Matrix) -> list[int]:
    """№28: Возвращает список всех неповторяющихся элементов матрицы."""
    counts = Counter(elem for row in matrix for elem in row)
    return [elem for elem, count in counts.items() if count == 1]


def task32(matrix: Matrix) -> Matrix:
    """№32: Удаляет строку и столбец на пересечении с минимальным элементом."""
    min_val = matrix[0][0]
    min_row, min_col = 0, 0
    for i, row in enumerate(matrix):
        for j, val in enumerate(row):
            if val < min_val:
                min_val, min_row, min_col = val, i, j

    print(f'Минимальный элемент: {min_val} (строка {min_row + 1}, столбец {min_col + 1})')
    return [
        [val for j, val in enumerate(row) if j != min_col]
        for i, row in enumerate(matrix)
        if i != min_row
    ]


def handle_functions_menu(matrix: Matrix) -> Matrix:
    """Обрабатывает подменю выбора алгоритмов обработки матрицы."""
    print('\nФУНКЦИИ:')
    print(
        ' 1. Вывести элементы массива, кратные 5, и их позиции.\n'
        ' 2. Упорядочить по возрастанию элементы каждого столбца матрицы.\n'
        ' 3. Найти номер строки и столбца максимального элемента.\n'
        ' 4. Найти все неповторяющиеся элементы двумерного массива.\n'
        ' 5. Удалить строку и столбец на пересечении с минимальным элементом.\n'
        ' 6. Назад.'
    )
    command = input(' [->] Введите команду: ')

    if command == '1':
        task5(matrix)
    elif command == '2':
        matrix = task17(matrix)
        print(' [*] Столбцы отсортированы по возрастанию:')
        print_matrix(matrix)
    elif command == '3':
        max_val, row, col = task24(matrix)
        print(
            f'  * Максимальное значение: {max_val}\n'
            f'  * Строка: {row + 1}\n'
            f'  * Столбец: {col + 1}'
        )
    elif command == '4':
        unique_els = task28(matrix)
        print(f'  Неповторяющиеся элементы: {unique_els}')
    elif command == '5':
        matrix = task32(matrix)
        print(' [*] Обновлённая матрица:')
        print_matrix(matrix)
    elif command == '6':
        pass
    else:
        print(' [!] Неверная команда.')

    return matrix


def main() -> None:
    """Главная функция запуска интерактивного консольного меню."""
    print('--- Программа для работы с массивами ---')
    print('---            v2.0                  ---')
    matrix: Matrix = []
    rows, cols = 0, 0

    while True:
        print('\nМЕНЮ:')
        print(' 1. Ввод размера массива')
        print(' 2. Создание массива (вручную/автоматически)')
        print(' 3. Просмотр созданного массива')
        print(' 4. Выполнение функций')
        print(' 5. Сохранить массив в текстовый файл')
        print(' 6. Выход')

        choice = input(' [->] Выберите пункт: ')

        if choice == '1':
            rows, cols = get_matrix_size()
            if rows > 0 and cols > 0:
                print(f' [*] Размер установлен: {rows}x{cols}')

        elif choice == '2':
            if rows <= 0 or cols <= 0:
                print(' [!] Сначала введите корректный размер массива (пункт 1).')
                continue
            print(' [?] Как Вы хотите создать массив?')
            print('  1. Вручную')
            print('  2. Автоматически')
            print('  3. Назад')
            sub_choice = input(' [->] Выберите вариант: ')
            if sub_choice == '1':
                matrix = create_matrix_manual(rows, cols)
                print(' [*] Массив создан вручную.')
            elif sub_choice == '2':
                matrix = create_matrix_random(rows, cols)
                print(' [*] Массив создан автоматически.')
            elif sub_choice == '3':
                continue
            else:
                print(' [!] Неверный ввод.')

        elif choice == '3':
            print(' Текущий массив:')
            print_matrix(matrix)

        elif choice == '4':
            if not matrix or not matrix[0]:
                print(' [!] Сначала создайте массив.')
                continue
            matrix = handle_functions_menu(matrix)

        elif choice == '5':
            save_matrix_to_file(matrix)

        elif choice == '6':
            print('Выход из программы.')
            break
        else:
            print(' [!] Неверный ввод. Попробуйте снова.')


if __name__ == '__main__':
    main()
