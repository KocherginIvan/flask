import flask
from flask import Flask, render_template, send_from_directory, request
from sql_parser import create_sql, update_book
import json
import sqlite3
app = flask.Flask(__name__)
# conn = sqlite3.connect('sqlite.db')
# cursor = conn.cursor()
def read_data_json(name):
    with open(f'{name}.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data
@app.route('/') # главная страница
def index():
    return render_template('index.html')
@app.route('/form/', methods= ['GET']) # главная страница
def form_get():
    conn = sqlite3.connect('sqlite.db')
    cursor = conn.cursor()
    books = []
    cursor.execute('SELECT a.FIO_author, b.book_name FROM author a, book b where b.author_id == a.id',)
    books_j = cursor.fetchall()
    for b in range(len(books_j)):
        books.append([b, books_j[b][0], books_j[b][1]])
    return render_template('form.html', books = books)
@app.route('/results/<book_id>') # главная страница
def results(book_id):
    conn = sqlite3.connect('sqlite.db')
    cursor = conn.cursor()
    cursor.execute('SELECT b.id, a.FIO_author, b.book_name, b.content, b.href FROM author a, book b where b.author_id == a.id and b.book_name = ?', (book_id,))
    book_sql = cursor.fetchall()
    author = book_sql[0][1]
    book = book_sql[0][2]
    content = book_sql[0][3]
    href = book_sql[0][4]
    return render_template('results.html', author=author, book=book, content=content, href=href)
@app.route('/update/')
def update():
    update_book()
    return render_template('update.html')
if __name__ == '__main__':
    app.run(debug=True)