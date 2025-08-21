import sqlalchemy
from sqlalchemy import Column, Integer, String, create_engine, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from parser import parse_soup, create_soup

engine = create_engine('sqlite:///orm.sqlite', echo=True)
Base = sqlalchemy.orm.declarative_base()
# Session = sessionmaker(bind=engine)
# session = Session()
class authors(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    FIO_author = Column(String, unique=True)
    def __init__(self, FIO_author):
        self.FIO_author = FIO_author
    def str(self):
        f'{self.id}) {self.FIO_author}'
        return f'{self.id}) {self.FIO_author}'
class books(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    author_id = Column(Integer, ForeignKey('authors.id'))
    book_name = Column(String)
    content = Column(String)
    href = Column(String)
    def __init__(self, author_id, book_name, content, href):
        self.author_id = author_id
        self.book_name = book_name
        self.content = content
        self.href = href
    def str(self):
        return f'{self.author_id} {self.book_name} {self.content}'
def add_all_authors(data, session):
    session.query(authors).delete()
    session.query(books).delete()
    author_list = []
    num = 1
    for i in data:
        auth_list = data[i]['Автор'].split(', ')
        for auth in auth_list:
            if auth not in author_list:
                author = authors(auth)
                session.add(author)
                author_list.append(auth)
                book = books(num, data[i]['Название книги'], data[i]['Краткое содержание'], data[i]['Ссылка на книгу'])
                session.add(book)
                num += 1
            else:
                author_id = session.query(books).filter(authors.FIO_author == auth).first().id
                book = books(author_id, data[i]['Название книги'], data[i]['Краткое содержание'], data[i]['Ссылка на книгу'])
                session.add(book)
def update_book(session):
    url = 'https://author.today'
    soup = create_soup(url)
    books_out = parse_soup(soup)
    add_all_authors(books_out, session)
    session.commit()

def book_list_form(session):
    books_j = []
    book_list = session.query(books).all()
    for book in book_list:
        count = session.query(books).filter(books.book_name == book.book_name).count()
        new_book = session.query(books).filter(books.book_name == book.book_name).all()
        if count > 1:
            book_author = session.query(authors).filter(authors.id == new_book[0].author_id).first().FIO_author
            for i in range(1, count):
                book_author += f', {session.query(authors).filter(authors.id == new_book[i].author_id).first().FIO_author}'
        else:
            book_author = session.query(authors).filter(authors.id == new_book[0].author_id).first().FIO_author
        if [book_author, new_book[0].book_name] not in books_j:
            books_j.append([book_author, new_book[0].book_name])
    return books_j

def result_book(name, session):
    new_book = session.query(books).filter(books.book_name == name).all()
    count = session.query(books).filter(books.book_name == name).count()
    if count > 1:
        book_author = session.query(authors).filter(authors.id == new_book[0].author_id).first().FIO_author
        for i in range(1, count):
            book_author += f', {session.query(authors).filter(authors.id == new_book[i].author_id).first().FIO_author}'
    else:
        book_author = session.query(authors).filter(authors.id == new_book[0].author_id).first().FIO_author
    name_book = new_book[0].book_name
    content = new_book[0].content
    href = new_book[0].href
    return book_author, name_book, content, href
if __name__ == '__main__':
    engine = create_engine('sqlite:///orm.sqlite', echo=True)
    Base = sqlalchemy.orm.declarative_base()
    # Session = sessionmaker(bind=engine)
    # session = Session()