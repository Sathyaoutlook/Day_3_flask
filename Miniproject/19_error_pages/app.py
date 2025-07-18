from flask import Flask, render_template

app = Flask(__name__)

profiles = [
    {"name": "Alice", "age": 28, "bio": "Web Developer from Bangalore"},
    {"name": "Bob", "age": 32, "bio": "Data Scientist from Mumbai"},
    {"name": "Charlie", "age": 25, "bio": "UI/UX Designer from Delhi"}
]

@app.route('/')
def index():
    return render_template('index.html', profiles=profiles)

@app.route('/profile/<name>')
def show_profile(name):
    for profile in profiles:
        if profile['name'].lower() == name.lower():
            return render_template('profile.html', profile=profile)
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
