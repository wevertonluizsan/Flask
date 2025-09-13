from flask import Flask , render_template, request, redirect,url_for
# cria uma instancia que sera o WSGI
app = Flask(__name__)

@app.route("/") # pagina principal

def welcome():
    return "<html><H1>Welcome to this course xxx<H1><html>"

@app.route("/index") # pagina principal

def index():
    return render_template('index.html')

# @app.route("/submit",methods=['GET', 'POST']) # pagina principal

# def submit():
#     if request.method == "POST":
#         name = request.form['name']
#         return f'hi {name}'
#     return render_template('form.html')

@app.route("/sucess/<int:score>")

def sucess(score):
    res =''
    if score >=50:
        res = 'PASS'
    else:
        res = 'FAIL'
    
    return render_template('result.html', results = res)

@app.route("/sucessres/<int:score>")
def sucessres(score):
    res =''
    if score >=50:
        res = 'PASS'
    else:
        res = 'FAIL'

    exp = {'res':res ,'score':score}
    
    return render_template('result1.html', resul = exp)

@app.route("/sucessif/<int:score>")
def sucessif(score):
   
    return render_template('result.html', results = score)

@app.route("/fail/<int:score>")
def fail(score):
   
    return render_template('result.html', results = score)

@app.route("/submit",methods=['GET', 'POST'])
def submit():
    total_score = 0
    if request.method == 'POST':
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        datascience = float(request.form['datascience'])

        total_score = (science+maths+datascience)/3
    else:
        return render_template('getresult.html')
   
    return redirect(url_for('sucessres',score=total_score))

if __name__ == "__main__":
    app.run(debug = True)

