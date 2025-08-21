import flask
from flask import Flask, render_template, send_from_directory, request
import json
import sqlalchemy
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from alchemy import result_book, book_list_form, update_book, authors, books
app = flask.Flask(__name__)
engine = create_engine('sqlite:///orm.sqlite', echo=True)
Base = sqlalchemy.orm.declarative_base()
Session = sessionmaker(bind=engine)
session = Session()
if session.query(books).count() == 0:
    update_book(session)
def read_data_json(name):
    with open(f'{name}.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        return data
@app.route('/') # главная страница
def index():
    return render_template('index.html')
@app.route('/form/', methods= ['GET']) # главная страница
def form_get():
    books = []
    books_j = book_list_form(session)
    for b in range(len(books_j)):
        books.append([b, books_j[b][0], books_j[b][1]])
    return render_template('form.html', books = books)
@app.route('/results/<book_id>') # главная страница
def results(book_id):
    author, book, content, href = result_book(book_id, session)
    return render_template('results.html', author=author, book=book, content=content, href=href)
@app.route('/update/')
def update():
    update_book(session)
    return render_template('update.html')
if __name__ == '__main__':
    app.run(debug=True)