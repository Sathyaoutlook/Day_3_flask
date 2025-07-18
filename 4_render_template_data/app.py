from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/user/<name>')
def user(name):
    return render_template('user.html', name=name, title="User Page")

@app.route('/courses')
def courses():
    course_list = ["Python", "Flask", "SQL", "Bootstrap"]
    return render_template('courses.html', courses=course_list, title="Courses")

@app.route('/auth')
def auth():
    is_logged_in = True
    return render_template('user.html', is_logged_in=is_logged_in, name="Guest", title="Login Status")

@app.route('/profile')
def profile():
    user = {"name": "Aarthi", "age": 24, "city": "Chennai"}
    return render_template('profile.html', user=user, title="User Profile")

@app.route('/date')
def current_date():
    now = datetime.now()
    return render_template('news.html', current_date=now, title="Today's News")

@app.route('/news')
def news():
    news_items = ["Launch of new product", "Stock price hits high", "Event announced"]
    return render_template('news.html', news_items=news_items, current_date=datetime.now(), title="News")

@app.route('/products')
def products():
    items = [
        {"name": "Monitor", "price": 8000},
        {"name": "Webcam", "price": 2500},
        {"name": "Speaker", "price": 1500}
    ]
    tax_rate = 0.18
    return render_template('products.html', products=items, tax=tax_rate, title="Product List")

if __name__ == '__main__':
    app.run(debug=True)
