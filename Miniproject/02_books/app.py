from flask import Flask, render_template

app = Flask(__name__)

books = [
    {'title': 'The Alchemist', 'author': 'Paulo Coelho'},
    {'title': 'To Kill a Mockingbird', 'author': 'Harper Lee'},
    {'title': '1984', 'author': 'George Orwell'},
    {'title': 'Pride and Prejudice', 'author': 'Jane Austen'}
]

@app.route('/')
def show_books():
    return render_template('index.html', books=books)

if __name__ == '__main__':
    app.run(debug=True)
