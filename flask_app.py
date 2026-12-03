#!/usr/bin/env python3

from flask import Flask, render_template

app = Flask(__name__)
app.config["DEBUG"] = True

#@app.route('/')
#def home():
#    return "<h1>Welcome to Dasmond's website</h>"

@app.route('/')
def index():
    return render_template("main_page.html")



















