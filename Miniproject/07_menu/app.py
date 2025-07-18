from flask import Flask, render_template

app = Flask(__name__)

@app.route('/menu')
def show_menu():
    menu_items = [
        {"name": "Margherita Pizza", "price": "$8.99", "category": "Main Course"},
        {"name": "Caesar Salad", "price": "$5.49", "category": "Appetizer"},
        {"name": "Chocolate Lava Cake", "price": "$4.99", "category": "Dessert"},
    ]
    return render_template('menu.html', menu=menu_items)

if __name__ == '__main__':
    app.run(debug=True)
