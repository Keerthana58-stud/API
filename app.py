from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
dbname = "PlacementCell1.db"

def init_db():
    with sqlite3.connect(dbname) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                studentName TEXT NOT NULL,
                studentEmail TEXT NOT NULL,
                sphone TEXT NOT NULL,
                sbranch TEXT NOT NULL,
                ssection TEXT NOT NULL,
                sAddress TEXT NOT NULL
            )
        ''')

init_db()


def single_post():
    


@app.route('/')
def index():
    return "Welcome to Placement Cell API! Use /home, /login or POST /students."

@app.route('/home')
def home():
    return "KEERTHANA GOUD"

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/students', methods=['POST'])
def create_student_data():
    data = request.get_json()
    studentName = data['studentName']
    studentEmail = data['studentEmail']
    sphone = data['sphone']
    sbranch = data['sbranch']
    ssection = data['ssection']
    sAddress = data['sAddress']
    with sqlite3.connect(dbname) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (studentName, studentEmail, sphone, sbranch, ssection, sAddress) VALUES (?, ?, ?, ?, ?, ?)",
            (studentName, studentEmail, sphone, sbranch, ssection, sAddress)
        )
        conn.commit()
    return jsonify({"status": "success"}), 201

if __name__ == "__main__":
    app.run(debug=True)
