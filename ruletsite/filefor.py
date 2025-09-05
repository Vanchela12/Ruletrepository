from flask import Flask, render_template, request


app = Flask(__name__)

@app.route('/')
def submit():

    return render_template("fileforsite.html")


if __name__ == "__main__":
    app.run(debug=True)