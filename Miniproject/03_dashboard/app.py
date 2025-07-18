from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def dashboard():
    user = {
        'name': 'Sathya',
        'notifications': 3,
        'messages': 5,
        'tasks': 2
    }
    return render_template('index.html', user=user)

if __name__ == '__main__':
    app.run(debug=True)
