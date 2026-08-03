import cmath as cm

print('Поддерживает комплексную математику.')

while True:
    try:
        x = float(input('Корень из какого числа хочешь найти?\n>>> '))
        break
    except ValueError:
        print('Введи число. Число должно быть либо положительное, либо отрицательное')

print(f'Корень из {x} = {cm.sqrt(x)}')

input()
