from flask import Flask, render_template

app = Flask(__name__)

@app.route('/movies')
def movie_info():
    movies = [
        {"title": "Inception", "director": "Christopher Nolan", "year": 2010},
        {"title": "Interstellar", "director": "Christopher Nolan", "year": 2014},
        {"title": "The Matrix", "director": "The Wachowskis", "year": 1999},
    ]
    return render_template('movies.html', movies=movies)

if __name__ == '__main__':
    app.run(debug=True)
