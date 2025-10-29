from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

# Initialize Flask app
app = Flask(__name__, template_folder='templates', static_folder='static')

# Debug info
print("Project path:", app.root_path)
print("Templates folder exists:", os.path.exists(os.path.join(app.root_path, 'templates')))
print("Files in templates:", os.listdir(os.path.join(app.root_path, 'templates')))

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Book Model
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    author = db.Column(db.String(120), nullable=False)
    year = db.Column(db.String(10), nullable=False)
    department = db.Column(db.String(100))
    phone = db.Column(db.String(15))

with app.app_context():
    db.create_all()

# Home (View + Search)
@app.route('/', methods=['GET', 'POST'])
def index():
    search_query = request.args.get('search')
    if search_query:
        books = Book.query.filter(Book.title.like(f"%{search_query}%")).all()
    else:
        books = Book.query.all()
    return render_template('view_books.html', books=books, search_query=search_query)

# Add Book
@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        year = request.form['year']
        department = request.form['department']
        phone = request.form['phone']

        new_book = Book(title=title, author=author, year=year, department=department, phone=phone)
        db.session.add(new_book)
        db.session.commit()
        return redirect('/')
    return render_template('book_form.html', book=None)

# Update Book
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_book(id):
    book = Book.query.get_or_404(id)
    if request.method == 'POST':
        book.title = request.form['title']
        book.author = request.form['author']
        book.year = request.form['year']
        book.department = request.form['department']
        book.phone = request.form['phone']
        db.session.commit()
        return redirect('/')
    return render_template('book_form.html', book=book)

# Delete Book
@app.route('/delete/<int:id>')
def delete_book(id):
    book = Book.query.get_or_404(id)
    db.session.delete(book)
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
