scores = []
sum_scores = 0


while True:
    score = int(input('Введи оценку (0 - закончить): '))

    if score == 0:
        break

    scores.append(score)
    sum_scores += score
count_scores = len(scores)


if count_scores == 0:
    print('Введи оценки.')
else:
    action = input('Выбери действие (1-Посчитать СР; 2-Посчитать кол-во; 3-посчитать цену за оценки;): ')

    match action:
        case '1': 
            print(f'Среднее арифметическое: {sum_scores/count_scores}. Оценки: {', '.join(map(str, scores))}')

        case '2':
            choice_count = input('Выбери, какие оценки ты хочешь посчитать (команда: loc) либо посчитать все (команда: glob): ')
            if choice_count == 'loc':
                count_score = int(input('Выбери оценку, количество которой хочешь посчитать (1/2/3/4/5): '))
                local_counter = scores.count(count_score)
                print(f'Количетсво «{choice_count}» равняется «{local_counter}»')

            elif choice_count == 'glob':
                two_counter = scores.count('2')
                three_counter = scores.count('3')
                four_counter = scores.count('4')
                five_counter = scores.count('5')
                global_count = two_counter + three_counter + four_counter + five_counter
                print(f'Общее количество всех оценок: {global_count}: {five_counter} пятерок; {four_counter} четверок; {three_counter} троек; {two_counter} двоек')

        case '3':
            price = 0
            two_counter = scores.count('2')
            three_counter = scores.count('3')
            four_counter = scores.count('4')
            five_counter = scores.count('5')

        case _:
            print('Неизветсная команда.')