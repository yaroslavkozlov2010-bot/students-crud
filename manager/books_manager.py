import sqlite3

def add_book(title, author, year):
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()

    cursor.execute('''
    INSERT INTO books (title, author, year)
    VALUES (?, ?, ?)
    ''', (title, author, year))

    conn.commit()
    conn.close()
    print(f'Книга {title} добавлена!')

# Подключаемся к базе
conn = sqlite3.connect('books.db')
cursor = conn.cursor()


def show_all_books():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM books')
    books = cursor.fetchall()

    conn.close()

    if not books:
        print('Книг пока нет.')
        return
    
    print('\nВсе книги:')
    for book in books:
        print(f'{book[0]}. {book[1]} - {book[2]} ({book[3]})')


def find_books_by_author(author):
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM books WHERE author LIKE ?', (f'%{author}%',))
    books = cursor.fetchall()

    conn.close()

    if not books:
        print(f'Книга автора {author} не найдена.')
        return

    print(f"\n Книги автора '{author}':")
    for book in books:
        print(f'{book[0]}. {book[1]} ({book[3]})')


def delete_book(book_id):
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()

    cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))

    if cursor.rowcount == 0:
        print(f'Книга с ID {book_id} не найдена.')
    else:
        print(f'Книга с ID {book_id} удалена.')

    conn.commit()
    conn.close()


def main():
    while True:
        print('\nМенеджер книг')
        print('1. Добавить книгу')
        print('2. Показать все книги')
        print('3. Найти книги по автору')
        print('4. Удалить книги по ID')
        print('5. Выйти')

        choice = input('Выбери действие: ')

        match choice:

            case '1':
                title = input('Название: ')
                author = input('Автор: ')
                year = int(input('Год: '))
                add_book(title, author, year)
            case '2':
                show_all_books()
            case '3':
                author = input('Автор: ')
                find_books_by_author(author)
            case '4':
                book_id = int(input('ID книги: '))
                delete_book(book_id)
            case '5':
                print('До свидания!')
                break
            case _:
                print('Неверный выбор.')

        

# Создание таблицы
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    year INTEGER
)
''')

conn.commit()
conn.close()

print('База данных и таблица успешно созданы!')

if __name__ == '__main__':
    main()