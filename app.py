from flask import Flask, render_template
import datetime

app = Flask(__name__)

@app.route('/')
def index():
    # Pass an initial time string to the template for context if needed
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)