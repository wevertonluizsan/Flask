from flask import Flask , render_template, request
# cria uma instancia que sera o WSGI
app = Flask(__name__)

@app.route("/") # pagina principal

def welcome():
    return "<html><H1>Welcome to this course xxx<H1><html>"

@app.route("/index") # pagina principal
def index():
    return render_template('index.html')

@app.route("/form",methods=['GET', 'POST']) # 
def form():
    if request.method == "POST":
        name = request.form['name']
        return f'hi {name}'
    return render_template('form.html')

@app.route("/submit",methods=['GET', 'POST']) # pagina principal
def submit():
    if request.method == "POST":
        name = request.form['name']
        return f'hi {name}'
    return render_template('form.html')

if __name__ == "__main__":
    app.run(debug = True)

