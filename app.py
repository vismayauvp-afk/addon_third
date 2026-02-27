from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="flaskk_app"
)

cursor = db.cursor(dictionary=True)

# Load login page
@app.route('/')
def home():
    return render_template('login.html')


# LOGIN API
@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()

        if not data or not data.get('name') or not data.get('email'):
            return jsonify({'error': 'Name and Email required'}), 400

        name = data['name'].strip().lower()
        email = data['email'].strip().lower()

        sql = "SELECT * FROM users WHERE LOWER(name)=%s AND LOWER(email)=%s"
        cursor.execute(sql, (name, email))
        user = cursor.fetchone()

        if user:
            return jsonify({'message': 'Login successful'}), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401

    except Exception as e:
        print("Login Error:", e)
        return jsonify({'error': 'Server error'}), 500


# SIGNUP API
@app.route('/api/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()

        if not data or not data.get('name') or not data.get('email'):
            return jsonify({'error': 'Name and Email required'}), 400

        name = data['name'].strip().lower()
        email = data['email'].strip().lower()

        # Check if user exists
        cursor.execute("SELECT * FROM users WHERE LOWER(email)=%s", (email,))
        existing_user = cursor.fetchone()

        if existing_user:
            return jsonify({'error': 'User already exists'}), 409

        # Insert new user
        cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
        db.commit()

        return jsonify({'message': 'Account created successfully'}), 201

    except Exception as e:
        print("Signup Error:", e)
        return jsonify({'error': 'Server error'}), 500


if __name__ == '__main__':
    app.run(debug=True)