from flask import Flask, render_template

app = Flask(__name__)

@app.route('/jobs')
def job_listings():
    jobs = [
        {"title": "Software Developer", "location": "Chennai", "company": "TechSoft"},
        {"title": "Data Analyst", "location": "Bangalore", "company": "DataCorp"},
        {"title": "UI/UX Designer", "location": "Mumbai", "company": "DesignHub"},
    ]
    return render_template('jobs.html', jobs=jobs)

if __name__ == '__main__':
    app.run(debug=True)
