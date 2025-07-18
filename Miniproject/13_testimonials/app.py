from flask import Flask, render_template

app = Flask(__name__)

@app.route('/testimonials')
def testimonials():
    feedbacks = [
        {"name": "Emma", "message": "This platform changed my career!", "rating": 5},
        {"name": "Liam", "message": "Great instructors and helpful support.", "rating": 4},
        {"name": "Sophia", "message": "Loved the interactive content!", "rating": 5}
    ]
    return render_template('testimonials.html', feedbacks=feedbacks)

if __name__ == '__main__':
    app.run(debug=True)
