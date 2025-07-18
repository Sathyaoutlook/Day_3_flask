from flask import Flask, render_template

app = Flask(__name__)

@app.route('/news')
def news():
    articles = [
        {"title": "AI Advances in 2025", "summary": "AI is transforming industries faster than expected.", "source": "TechCrunch"},
        {"title": "Quantum Computing Breakthrough", "summary": "New algorithm improves quantum error correction.", "source": "Wired"},
        {"title": "Python 4.0 Release", "summary": "Major changes in syntax and performance optimizations.", "source": "The Verge"}
    ]
    return render_template('news.html', articles=articles)

if __name__ == '__main__':
    app.run(debug=True)
