# Uncomment the line below to install Flask package
#!pip install flask  

import pandas as pd
from flask import Flask, render_template
app = Flask("MyApp")

@app.route('/')
def hello_world():
    return render_template('index.html', result=output)
    #return output
app.run(host='localhost', port=4444)

if __name__ == "__main__":
    app.run(debug=True)
