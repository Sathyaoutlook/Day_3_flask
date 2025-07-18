from flask import Flask, render_template

app = Flask(__name__)

@app.route('/faq')
def faq():
    faqs = [
        {"question": "What is Flask?", "answer": "Flask is a lightweight web framework in Python."},
        {"question": "Is Flask good for beginners?", "answer": "Yes, it is simple and easy to learn."},
        {"question": "Can I use Flask with HTML/CSS?", "answer": "Absolutely! You can integrate any frontend code."},
        {"question": "Does Flask support database connections?", "answer": "Yes, you can connect to databases like SQLite, MySQL, PostgreSQL."}
    ]
    return render_template("faq.html", faqs=faqs)

if __name__ == '__main__':
    app.run(debug=True)
