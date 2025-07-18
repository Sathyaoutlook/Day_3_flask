from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    username = "Mahesh"
    return render_template('home.html', username=username, title="Home")

@app.route('/courses')
def courses():
    course_list = ["Python", "Flask", "Jinja"]
    logged_in = True
    return render_template('home.html', courses=course_list, logged_in=logged_in, title="Courses")

@app.route('/scores')
def scores():
    score_list = [92, 75, 88, 45, 100]
    return render_template('scores.html', scores=score_list, today=datetime.now(), title="Scores")

@app.route('/products')
def products():
    product_data = [
        {"name": "Laptop", "price": 50000},
        {"name": "Mouse", "price": 500},
        {"name": "Keyboard", "price": 1000}
    ]
    user_role = "admin"
    name = "john"
    description = "<strong>This product is high-quality and reliable.</strong>"
    return render_template('products.html', products=product_data, role=user_role, name=name, description=description, title="Products")

if __name__ == '__main__':
    app.run(debug=True)
