def get_week_number() -> str:
    try:
        week_number = input('Введи номер недели: ')

        if not week_number:
            if input('Ничего не написано. Завершить работу? (1/0): ') == '1':
                return ''
        week_number = int(week_number)

    except ValueError:
        return 'Нужно написать число.'
    
    if week_number & 1:
        return 'Неделя нечетная - физра'
    return 'Неделя четная - физика'


def main():
    print(get_week_number())


if __name__ == '__main__':
    main()