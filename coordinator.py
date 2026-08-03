try:
    # Поиск расстояния вектора
    numbers = input('Введи 4 числа через пробел: ').split() 

    coordinates = list(map(float, numbers))

    x1, y1, x2, y2 = coordinates

except ValueError:
    print('Нужно ввести числа. либо целые, либо десятичные дроби')

print('Координаты:', ((x2 - x1)**2 + (y2 - y1)**2)**(1/2))

input('')
