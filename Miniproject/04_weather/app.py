from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def weather_form():
    return render_template('index.html')

@app.route('/weather')
def show_weather():
    city = request.args.get('city')
    data = {
        'city': city,
        'temperature': '30°C',
        'condition': 'Sunny'
    }
    return render_template('weather.html', weather=data)

if __name__ == '__main__':
    app.run(debug=True)
