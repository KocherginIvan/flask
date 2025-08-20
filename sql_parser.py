import sqlite3
from parser import parse_soup, create_soup

def create_sql(data_j):
    conn = sqlite3.connect('sqlite.db')
    cursor = conn.cursor()
    num_author = 1
    cursor.execute('DELETE FROM author')
    cursor.execute('DELETE FROM book')
    author = []
    for i in data_j:
        data_author = data_j[i]['Автор'].split(', ')
        for j in data_author:
            if j not in author:
                author.append(j)
                cursor.execute('INSERT INTO author (id, FIO_author) VALUES (?, ?)', (num_author, j))
                num_author += 1
    num_author = 1
    for i in data_j:
        data_author = data_j[i]['Автор'].split(', ')
        for j in data_author:
            cursor.execute('SELECT * FROM author where FIO_author = ?', (j,))
            author_sql = cursor.fetchall()
            if author_sql:
                cursor.execute('INSERT INTO book (id, author_id, book_name, content, href) VALUES (?, ?, ?, ?, ?)',
                               (num_author, author_sql[0][0], data_j[i]['Название книги'],
                                data_j[i]['Краткое содержание'],
                                data_j[i]['Ссылка на книгу']))
                num_author += 1
    conn.commit()
def update_book():
    url = 'https://author.today'
    soup = create_soup(url)
    books_out = parse_soup(soup)
    create_sql(books_out)


if __name__ == '__main__':
    update_book()