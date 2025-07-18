from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/event')
def event():
    event_name = "Tech Conference 2025"
    event_date = "2025-12-31 18:00:00"
    return render_template("event.html", event_name=event_name, event_date=event_date)

if __name__ == '__main__':
    app.run(debug=True)
