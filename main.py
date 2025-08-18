import flask
from flask import Flask, render_template, send_from_directory, request
import os
import json
from parser import parse_soup, create_soup, create_json
app = flask.Flask(__name__)
def read_data_json(name):
    with open(f'{name}.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data
@app.route('/') # главная страница
def index():
    return render_template('index.html')
@app.route('/form/', methods= ['GET']) # главная страница
def form_get():
    books_j = read_data_json('books')
    books = []
    for b in books_j.keys():
        books.append([b, books_j[b]['Автор'], books_j[b]['Название книги']])
    return render_template('form.html', books = books)
@app.route('/form/', methods=['POST'])  # главная страница
def form_post():
    text = request.form['Произведение']
    print(type(text))
    print(request.values)
    books_j = read_data_json('books')
    books = []
    for b in books_j.keys():
        books.append([b, books_j[b]['Автор'], books_j[b]['Название книги']])
    return render_template('form.html', books=books)
@app.route('/results/<book_id>') # главная страница
def results(book_id):
    books_j = read_data_json('books')
    author = books_j[book_id]['Автор']
    book = books_j[book_id]['Название книги']
    content = books_j[book_id]['Краткое содержание']
    href = books_j[book_id]['Ссылка на книгу']
    # return render_template('results.html', props={'first': 'java'})
    return render_template('results.html', author=author, book=book, content=content, href=href)
@app.route('/update/')
def update():
    url = 'https://author.today'
    soup = create_soup(url)
    books_out = parse_soup(soup)
    create_json(books_out, 'books')
    return render_template('update.html')
if __name__ == '__main__':
    app.run(debug=True)