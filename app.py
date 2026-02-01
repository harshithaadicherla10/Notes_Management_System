# app.py
# Notes Management System using Flask + MySQL
# Includes: Register, Login, Forgot Password, Reset Password, Logout, Notes CRUD

from flask import Flask, render_template, request, redirect, session, flash, url_for
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "myverysecretkey"   # change in production


# -------------------------------
# Database Connection
# -------------------------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Harshu@1001",
        database="notes_db"
    )


# -------------------------------
# Home Redirect
# -------------------------------
@app.route('/')
def home():
    if 'user_id' in session:
        return redirect('/viewall')
    return redirect('/login')


# -------------------------------
# Register
# -------------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = generate_password_hash(request.form['password'])

        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
            (username, email, password)
        )
        db.commit()

        flash("Registration successful! You can now log in.")
        return redirect('/login')

    return render_template('register.html')


# -------------------------------
# Login
# -------------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cursor.fetchone()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash(f"Welcome, {user['username']}!")
            return redirect('/viewall')
        else:
            flash("Invalid username or password")

    return render_template('login.html')


# -------------------------------
# Forgot Password
# -------------------------------
@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()

        if user:
            session['reset_user_id'] = user['id']
            return redirect('/reset-password')
        else:
            flash("Email not registered")

    return render_template('forgot_password.html')


# -------------------------------
# Reset Password
# -------------------------------
@app.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if 'reset_user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        new_password = generate_password_hash(request.form['password'])

        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "UPDATE users SET password=%s WHERE id=%s",
            (new_password, session['reset_user_id'])
        )
        db.commit()

        session.pop('reset_user_id')
        flash("Password reset successful. Please login.")
        return redirect('/login')

    return render_template('reset_password.html')


# -------------------------------
# About
# -------------------------------
@app.route('/about')
def about():
    return render_template('about.html')

# -------------------------------
# contact
# -------------------------------
@app.route('/contact')
def contact():
    return render_template('contact.html')

# -------------------------------
# View All Notes
# -------------------------------
@app.route('/viewall')
def viewall():
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM notes WHERE user_id=%s ORDER BY created_at DESC",
        (session['user_id'],)
    )
    notes = cursor.fetchall()

    return render_template('viewnotes.html', notes=notes)


# -------------------------------
# Add Note
# -------------------------------
@app.route('/addnote', methods=['GET', 'POST'])
def addnote():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO notes (title, content, user_id) VALUES (%s, %s, %s)",
            (title, content, session['user_id'])
        )
        db.commit()

        flash("Note added successfully.")
        return redirect('/viewall')

    return render_template('addnote.html')


# -------------------------------
# View Single Note
# -------------------------------
@app.route('/viewnotes/<int:note_id>')
def viewnote(note_id):
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM notes WHERE id=%s AND user_id=%s",
        (note_id, session['user_id'])
    )
    note = cursor.fetchone()

    return render_template('singlenote.html', note=note)


# -------------------------------
# Update Note
# -------------------------------
@app.route('/updatenote/<int:note_id>', methods=['GET', 'POST'])
def updatenote(note_id):
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        cursor.execute(
            "UPDATE notes SET title=%s, content=%s WHERE id=%s AND user_id=%s",
            (title, content, note_id, session['user_id'])
        )
        db.commit()

        flash("Note updated successfully.")
        return redirect('/viewall')

    cursor.execute(
        "SELECT * FROM notes WHERE id=%s AND user_id=%s",
        (note_id, session['user_id'])
    )
    note = cursor.fetchone()

    return render_template('updatenote.html', note=note)


# -------------------------------
# Delete Note
# -------------------------------
@app.route('/deletenote/<int:note_id>', methods=['POST'])
def deletenote(note_id):
    if 'user_id' not in session:
        return redirect('/login')

    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "DELETE FROM notes WHERE id=%s AND user_id=%s",
        (note_id, session['user_id'])
    )
    db.commit()

    flash("Note deleted successfully.")
    return redirect('/viewall')


# -------------------------------
# Logout
# -------------------------------
@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully.")
    return redirect('/login')


# -------------------------------
# Run App
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)
