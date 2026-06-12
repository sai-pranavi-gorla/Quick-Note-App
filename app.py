from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database table
def init_db():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL
    )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/', methods=['GET', 'POST'])
def home():
    conn = sqlite3.connect('notes.db')
    cursor = conn.cursor()

    if request.method == 'POST':
        note = request.form['note']
        cursor.execute("INSERT INTO notes (content) VALUES (?)", (note,))
        conn.commit()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)

if __name__ == '__main__':
    app.run(debug=True)