from flask import Flask, request, render_template
ny = crunch.name[crunch.city=="New York"]
#print(ny)
app = Flask ("crunchbase")
@app.route('/')
def crunch_ny():
    return render_template('index.html', result=ny)

app.run(host='localhost', port=6868)