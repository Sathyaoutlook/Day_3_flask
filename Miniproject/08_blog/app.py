from flask import Flask, render_template

app = Flask(__name__)

@app.route('/blog')
def blog():
    posts = [
        {"title": "Learning Flask Basics", "author": "Alice", "content": "Flask is a lightweight WSGI web application framework."},
        {"title": "Understanding Jinja2", "author": "Bob", "content": "Jinja2 is a powerful templating engine for Python."},
        {"title": "Deploying Flask Apps", "author": "Charlie", "content": "You can deploy Flask apps using Heroku, Render, or any cloud platform."}
    ]
    return render_template('blog.html', posts=posts)

if __name__ == '__main__':
    app.run(debug=True)
