from datetime import datetime
import os


def save_order(menu: dict, shawarmas: list, price: int) -> None:
    """
    Функция должна сохранять заказы в текстовый файл orders.txt

    The function have to save orders to text file orders.txt

    """
    with open('orders.txt', 'a', encoding='utf-8') as file:
        file.write(f'--- Заказ ---\n')
        for item in shawarmas:
            file.write(f'- {item} {menu[item]} руб.\n')
        file.write(f'Итого: {price} руб.\n')
        file.write(f'Время: {datetime.now().strftime("%Y-%m-%d %H:%M")}\n')
        file.write('-' * 50 + '\n')  # Пустая строка между заказами


# ОСНОВА
menu = {
    'смоленский парень': 300,
    'брат из брянска': 300,
    'классика с курицей': 280,
    'Двойное мясо': 420,
    'острая с халапеньо': 340,
    'с сыром и грибами': 370,
    'вегетарианская': 310,
    'люкс с мраморной говядиной': 450,
    'с картошкой фри внутри': 330,
    'барбекю с беконом': 390,
    'домашняя': 350,
    'с мясом ягненка': 440
}

shawarmas = []
price = 0

while input('Введи 0, чтобы закончить. Чтобы начать/продолжить, введи Enter: ') != '0':

    print('Меню:')
    for shawarma in menu:
        print(shawarma)
    print(' ')

    shawarma = input('Введи название шаурмы: ').lower()

    # Показывает шаурму и цену этой шаурмы. Если ее нет, то начинает цикл заново
    if shawarma in menu:
        print(f'{shawarma} - {menu[shawarma]} руб')
    else:
        print('Такой нет в меню')
        continue

    add_shawarma = input('Добавить шаурму? (да/нет): ').lower()
    if add_shawarma == 'да':
        shawarmas.append(shawarma)
        price += menu[shawarma]

    add_pork = input('Добавать свинину? (да/нет): ').lower()    
    if add_pork == 'да':
        price += 10  # прибавляет 10 рублей, если покупатель выбрал свинину
        
    save_order(menu, shawarmas, price)

# Финальный чек
print('\n--- Ваш заказ ---')
for item in shawarmas:
    print(f'- {item} {menu[item]} руб.')
print(f'Итого: {price} руб.')

print(f"Файл был сохранен по этому пути: {os.path.abspath('orders.txt')}")

input()
