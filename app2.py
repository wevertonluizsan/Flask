from flask import Flask
# cria uma instancia que sera o WSGI
app = Flask(__name__)

@app.route("/") # pagina principal

def welcome():
    return "<html><H1>Welcome to this course<H1><html>"


@app.route("/ind") # pagina principal

def index():
    return "welcome 2"


if __name__ == "__main__":
    app.run(debug = True)