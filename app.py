# from flask import Flask
# app=Flask(__name__)
# @app.route("/")
# def home():
#     return "Hello, World!"
# @app.route('/about')
# def about():
#     return "<h2> fsfsfs <h2/>" \
#     "<p> sdsad </p>"
# @app.route('/contact/<name>')
# def contact(name):
#     return f"<h2>Контактна информация {name} </h2>"
# @app.route('/number/<int:num>')
# def number(num):
#     return f"<h2> adadad: {num} <h2/>"
# if __name__ =='__main__':
#     app.run(debug=True)



# from flask import Flask
# app=Flask(__name__)
# @app.route("/")
# def home():
#     return "Hello, World!"
# @app.route('/about')
# @app.route("/square/<int:number>")
# def square(number):
#     result = number ** 2
#     return str(result)
# if __name__ =='__main__':
#     app.run(debug=True)


from flask import Flask
app=Flask(__name__)
@app.route("/")
def home():
    return "це міій сервер "
@app.route('/about')
def about():
    return "<h2> я мега ультра крутий автор <h2/>" \
    "<p> (дуже) </p>"
@app.route('/skills')
def skills():
    return f"<h2>якість там навички </h2>"
@app.route('/contact')
def contact(name):
    return f"<h2>Контактна информация {name} </h2>"
@app.route("/temperature/<int:t>")
def temperature(t):
    if t < 0:
        return "Мороз"
    elif 0 <= t < 20:
        return "Прохолодно"
    elif 20 <= t < 30:
        return "Тепло"
    else:  
        t >= 30
        return "Спека"
@app.route("/math/<operation>/<int:a>/<int:b>")
def math(operation, a, b):
    if operation == "add":
        result = a + b
    elif operation == "sub":
        result = a - b
    elif operation == "mul":
        result = a * b
    elif operation == "div":
        if b == 0:
            return "Помилка: ділення на нуль"
        result = a / b
    else:
        return "Невідома операція"
    return str(result)
if __name__ =='__main__':
    app.run(debug=True)