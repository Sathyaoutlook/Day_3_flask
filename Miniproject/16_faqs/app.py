from flask import Flask, render_template

app = Flask(__name__)

@app.route('/profiles')
def profiles():
    users = [
        {"name": "Ananya", "role": "Designer", "location": "Chennai", "image": "ananya.png"},
        {"name": "Rahul", "role": "Full Stack Developer", "location": "Mumbai", "image": "rahul.png"},
        {"name": "Sara", "role": "Project Manager", "location": "Bangalore", "image": "sara.png"}
    ]
    return render_template("profiles.html", users=users)

if __name__ == '__main__':
    app.run(debug=True)
