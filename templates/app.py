# Importing library
import os
from flask import Flask, request, jsonify, render_template

website = Flask('Assistify Website')

@website.route('/')
def index():
    return render_template('index.html')


# Running the flask application
if __name__ == '__main__':
    website.run(debug=True)
