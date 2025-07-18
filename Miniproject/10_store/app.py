from flask import Flask, render_template

app = Flask(__name__)

@app.route('/store')
def store():
    products = [
        {"name": "Wireless Mouse", "price": 799, "image": "mouse.jpg"},
        {"name": "Keyboard", "price": 1199, "image": "keyboard.jpg"},
        {"name": "USB-C Cable", "price": 299, "image": "usb.jpg"}
    ]
    return render_template('store.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)
