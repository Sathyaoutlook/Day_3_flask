from flask import Flask, render_template

app = Flask(__name__)

@app.route('/courses')
def courses():
    course_list = [
        {"title": "Python for Beginners", "instructor": "Alice Smith", "duration": "6 weeks"},
        {"title": "Web Development with Flask", "instructor": "John Doe", "duration": "8 weeks"},
        {"title": "Data Analysis with Pandas", "instructor": "Sara Lee", "duration": "4 weeks"}
    ]
    return render_template('courses.html', courses=course_list)

if __name__ == '__main__':
    app.run(debug=True)
