from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def welcome():
    return "welcome on my webpage"


@app.route('/hello/<string:name>')
def hello(name: str):
    return f"hello {name}"


@app.route('/welcomewithtemplate')
def welcomewithtemplate():
    return render_template("welcomewithtemplate.html")


@app.route('/hellowithtemplate/<string:name>')
def hellowithtemplate(name: str):
    return render_template("hellowithtemplate.html", name=name)


# necessary to run flask app as a stand alone python program
if __name__ == "__main__":
    app.run(debug=True)
