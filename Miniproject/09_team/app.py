from flask import Flask, render_template

app = Flask(__name__)

@app.route('/team')
def team():
    members = [
        {"name": "Alice", "role": "Project Manager", "photo": "alice.jpg"},
        {"name": "Bob", "role": "Frontend Developer", "photo": "bob.jpg"},
        {"name": "Charlie", "role": "Backend Developer", "photo": "charlie.jpg"}
    ]
    return render_template('team.html', members=members)

if __name__ == '__main__':
    app.run(debug=True)
