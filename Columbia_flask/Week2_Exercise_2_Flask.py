# Uncomment the line below to install Flask package
#!pip install flask

#Interactive view    

from flask import Flask, request, render_template
app = Flask(__name__)

@app.route('/')
def my_form():
    return render_template("my-form.html")

@app.route('/', methods=['POST'])
def my_form_post():
    val = request.form['userinput']  #feature of the requests library
    processed_text = val.upper()
    return str(processed_text)

app.run(host='localhost', port=5003)


if __name__ == "__main__":  #entry point #dunder methods
    app.run(debug=True)
