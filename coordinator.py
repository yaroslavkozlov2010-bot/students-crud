while True:
    try:
        # Поиск расстояния вектора
        numbers = input('Введи 4 числа через пробел (x1, y1, x2, y2): ').split()

        if not numbers:
            off = input('Вы ничего не ввели. выключить программу? (да/нет)\n')
            
            match off:
                case 'да':
                    break
                case 'нет':
                    continue
            

        if len(numbers) != 4:
            print(f'Нужно ввести 4 числа, а не {len(numbers)}')
            continue

        coordinates = list(map(float, numbers))

        x1, y1, x2, y2 = coordinates
        break
    except ValueError:
        print('Нужно ввести числа. либо целые, либо десятичные дроби')

print('Координаты:', ((x2 - x1)**2 + (y2 - y1)**2)**(1/2))

input('')
