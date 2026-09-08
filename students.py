students = []


def safe_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Введи целое число.')


def add_student() -> None:
    n = safe_int('Сколько студентов: ')

    for _ in range(n):
        new_student = input('Введи ФИО студента: ').strip()

        if new_student in students:
            print(f'Студент «{new_student}» уже есть в списке')
        else:
            students.append(new_student)
            print(f'Студент «{new_student}» добавлен')


def delete_student() -> None:
    name_student = input('Введи имя студена (0 - завершить): ').strip()
    if name_student == '0':
        print('Удаление отменено.')
        return

    if name_student in students:
        students.remove(name_student)
        print(f'Студент «{name_student}» удален из списка.')
    else:
        print(f'Имя «{name_student}» не найдено.')


def show_students() -> None:
    print('Список студентов колледжа:')
    for i, student in enumerate(students, 1):
        print(f'{i}. {student}')


def main():
    while True:
        print('1 - Добавить студента в список.')
        print('2 - Показать список студентов.')
        print('3 - Удалить студента из списка.')
        print('0 - Выход.')
        action = input('Выбери число: ')

        match action:
            case '1':
                add_student()
            case '2' if students: # Показывает список, если список students не пустой
                show_students()
            case '3' if students:
                delete_student()
            case '0':
                break
            case _:
                print('Ошибка: не та команда либо нет списка.')

if __name__ == '__main__':
    main()