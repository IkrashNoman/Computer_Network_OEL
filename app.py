from flask import Flask, render_template,request, redirect, url_for
from models import add_user, create_table,get_db_connection,delete_user
import os
app = Flask(__name__)

secret_key = os.urandom(12).hex()

@app.route('/Add' ,methods = ['GET', 'POST'])
@app.route('/Add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        result = add_user()  
        if "Error" in result:
            return render_template('Add.html', error=result) 
        return redirect(url_for('display'))  
    return render_template('Add.html')


@app.route('/Delete', methods=['GET', 'POST'])
def delete():
    error = ''  # Initialize error message
    
    if request.method == 'POST':
        
        username = request.form.get('username')
        delete = request.form.get('Delete')

        result = delete_user(username, delete)
        
        if "Error" in result:
            error = result
        else:
            error = "User deleted successfully"
            return redirect(url_for('display'))

    return render_template('Delete.html', error=error)


@app.route('/Display', methods=['GET', 'POST'])
def display():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":
        searched = request.form.get('search')
        if searched:
            search_pattern = f"%{searched}%"
            cursor.execute("SELECT * FROM user_data WHERE username LIKE %s OR ip LIKE %s OR dns LIKE %s or class Like %s", 
                           (search_pattern, search_pattern, search_pattern, search_pattern))
        else:
            cursor.execute("SELECT * FROM user_data")
    else:
        cursor.execute("SELECT * FROM user_data")
    
    users = cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template('Display.html', users=users)


@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    create_table()
    app.run(debug=True)