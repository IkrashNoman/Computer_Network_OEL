from flask import Flask, render_template
from models import add_user, create_table
app = Flask(__name__)


@app.route('/Add' ,methods = ['GET', 'POST'])
def add():
    if request.method == 'post':
        add_user()
    return render_template('Add.html')

@app.route('/Delete')
def delete():
    return render_template('Delete.html')

@app.route('/Display')
def display():
    return render_template('Display.html')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    create_table()
    app.run(debug=True)