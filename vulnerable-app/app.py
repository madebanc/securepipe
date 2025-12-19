"""
Vulnerable Flask Application for Security Testing
Developer: OYANOGBEZINA DANIEL
WARNING: This app contains INTENTIONAL security vulnerabilities for testing purposes
NEVER deploy this to production!
"""

from flask import Flask, request, render_template_string
import sqlite3
import os
import subprocess

app = Flask(__name__)

# VULNERABILITY 1: Hardcoded credentials (will be caught by secret scanner)
API_KEY = "sk-1234567890abcdefghijklmnop"
DATABASE_PASSWORD = "SuperSecret123!"
AWS_SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# VULNERABILITY 2: SQL Injection
@app.route('/user')
def get_user():
    user_id = request.args.get('id')
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    # Vulnerable: No parameterized query
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return str(result)

# VULNERABILITY 3: XSS (Cross-Site Scripting)
@app.route('/search')
def search():
    query = request.args.get('q', '')
    # Vulnerable: No output encoding
    html = f"""
    <html>
    <body>
        <h1>Search Results for: {query}</h1>
    </body>
    </html>
    """
    return render_template_string(html)

# VULNERABILITY 4: Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host', 'localhost')
    # Vulnerable: No input validation
    result = subprocess.check_output(f"ping -c 1 {host}", shell=True)
    return result

# VULNERABILITY 5: Insecure Deserialization
@app.route('/load')
def load_data():
    import pickle
    data = request.args.get('data')
    # Vulnerable: Untrusted deserialization
    obj = pickle.loads(data.encode())
    return str(obj)

# VULNERABILITY 6: Path Traversal
@app.route('/file')
def read_file():
    filename = request.args.get('name')
    # Vulnerable: No path validation
    with open(f"/var/www/{filename}", 'r') as f:
        return f.read()

# VULNERABILITY 7: Weak Cryptography
@app.route('/hash')
def hash_password():
    import hashlib
    password = request.args.get('password')
    # Vulnerable: Using MD5
    hashed = hashlib.md5(password.encode()).hexdigest()
    return f"Hashed: {hashed}"

# VULNERABILITY 8: Debug mode enabled
if __name__ == '__main__':
    # Vulnerable: Debug mode in production
    app.run(host='0.0.0.0', port=5000, debug=True)
