def safe_int(prompt: str) -> int:
    """Проверяет, чтобы было введено целое число (int)."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Введи целое число.')

# Сохранение списка студентов в файл students.txt
def save_student(students: list) -> None:
    """Сохраняет список в текстовый файл students.txt"""
    with open('students.txt', 'w', encoding='utf-8') as f:
        for student in students:
            f.write(f'Студент: {student}' + '\n')

# Загрузка списка студентовм из файла students.txt
def load_students() -> list:
    """Загружает список студентов из файла students.txt"""
    try:
        with open('students.txt', 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def add_student(students: list) -> None:
    """Добавляет нового студента в список."""
    n = safe_int('\nСколько студентов добавить в список: ')

    for _ in range(n):
        new_student = input('Введи ФИО студента (Enter - завершить работу): ').strip()

        if new_student == '':
            return
        
        if new_student in students:
            print(f'Студент «{new_student}» уже есть в списке')
        else:
            students.append(new_student)
            print(f'Студент «{new_student}» добавлен')
        print()


def delete_student(students: list) -> None:
    """Удаляет студента из списка по имени."""
    name_student = input('\nВведи имя студента (0 - завершить): ').strip()
    if name_student == '0':
        print('\nУдаление отменено.\n')
        return

    if name_student in students:
        students.remove(name_student)
        print(f'Студент «{name_student}» удален из списка.')
    else:
        print(f'Имя «{name_student}» не найдено.')
    print()


def show_students(students: list) -> None:
    """Показывает список студентов."""
    print('\nСписок студентов колледжа:')
    for i, student in enumerate(students, 1):
        print(f'{i}. {student}')
    print()


def main():
    students = load_students()

    while True:
        print('1 - Добавить студента в список.')
        print('2 - Показать список студентов.')
        print('3 - Удалить студента из списка.')
        print('0 - Выход.')
        action = input('Выбери число: ')

        match action:
            case '1':
                add_student(students)
            case '2' | '3' if not students:
                print('\nОшибка: нет списка.\n')
            case '2':
                show_students(students)
            case '3':
                delete_student(students)
            case '0':
                save_student(students)
                break
            case _:
                print('Неизвестная команда.')

if __name__ == '__main__':
    main()