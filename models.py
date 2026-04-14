from flask import request, render_template, url_for, redirect
import mysql.connector
import logging

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="B@@zigar.com",
        database="cnoel"
    )
    return connection

def ipcheck(ip: str):
    segments = ip.split('.')
    
    if len(segments) != 4:
        return False, "Invalid IP format: Must contain exactly 3 dots"
    
    for segment in segments:
        if not segment.isdigit():
            return False, f"Invalid segment '{segment}': Must be a number"
        num = int(segment)
        if num < 0 or num > 255:
            return False, f"Invalid segment '{segment}': Must be between 0 and 255"
    
    first_octet = int(segments[0])
    
    if 0 <= first_octet <= 127:
        ip_class = 'A'
    elif 128 <= first_octet <= 191:
        ip_class = 'B'
    elif 192 <= first_octet <= 223:
        ip_class = 'C'
    elif 224 <= first_octet <= 239:
        ip_class = 'D'
    elif 240 <= first_octet <= 255:
        ip_class = 'E'
    else:
        ip_class = 'Unknown'

    return True, ip_class

def create_table():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_data (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) NOT NULL unique,
            dns VARCHAR(255) NOT NULL unique,
            ip VARCHAR(35) NOT NULL unique,
            class VARCHAR(1) NOT NULL
        )
    """)
    connection.commit()
    cursor.close()
    connection.close()

def add_user():
    if request.method == "POST":
        username = request.form.get('username')
        dns = request.form.get('dns')
        ip = request.form.get('ip')

        valid_ip, ip_class = ipcheck(ip)
        
        if not valid_ip:
            return f"Error: {ip_class}"
        
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO user_data (username, dns, ip, class)
            VALUES (%s, %s, %s, %s)
        """, (username, dns, ip, ip_class))

        connection.commit()
        cursor.close()
        connection.close()
        return "User added successfully"


def delete_user(username, delete):
    connection = get_db_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("""
            DELETE FROM user_data WHERE username = %s AND (ip = %s OR dns = %s)
        """, (username, delete, delete))
        
        connection.commit() 
        
        if cursor.rowcount == 0:
            return f"Error: No matching data found to delete."
        
        return "User deleted successfully"

    except Exception as e:
        return f"Error: {str(e)}"
    finally:
        cursor.close()
        connection.close()


    
    