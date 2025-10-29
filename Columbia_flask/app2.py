from flask import Flask, render_template, Response, request, send_from_directory, render_template
from flask import request
import subprocess
import json
import shlex
import socket
import time

app = Flask(__name__)

actors = {
  "actorname":[
  {
    "displayName": "john wick",
    "name": "john"
  },
  {
    "displayName": "george clooney",
    "name": "george"
  },
  {
    "displayName": "brad pitt", 
    "name": "brad"
  }
  ]
 }


@app.route('/actors')
def theactors():

     return render_template('actors.html', actors=actors)

if __name__ == '__main__':
  app.run(host='127.0.0.1', port=5004, debug=True)

