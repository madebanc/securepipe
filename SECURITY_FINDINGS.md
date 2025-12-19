# Security Findings Report

## Bandit Scan Results

**Scan Date**: December 2025
**Total Issues**: 6
**Code Lines Scanned**: 59

---

## Critical Issues

### 1. Flask Debug Mode in Production (B201)
**Severity**: HIGH  
**Confidence**: Medium  
**Location**: Line 84

**Vulnerable Code:**
```python
app.run(host='0.0.0.0', port=5000, debug=True)
```

**Risk:**
- Exposes Werkzeug debugger to attackers
- Allows arbitrary code execution via debug console
- Reveals source code and system information
- Enables remote code execution (RCE)

**Fix:**
```python
# Development
if __name__ == '__main__':
    import os
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)

# Production
app.run(host='0.0.0.0', port=5000, debug=False)
```

**Best Practice:**
```python
# Use environment variables
import os

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.environ.get('FLASK_ENV') == 'development'
    )
```

---

## High Risk Issues

### 2. Pickle Deserialization (B301)
**Severity**: Medium  
**Confidence**: High  
**Location**: Line 61

**Vulnerable Code:**
```python
data = request.args.get('data')
obj = pickle.loads(data.encode())
return str(obj)
```

**Risk:**
- Arbitrary code execution via malicious pickle data
- Remote code execution (RCE)
- System compromise

**Attack Example:**
```python
import pickle
import os

class Exploit:
    def __reduce__(self):
        return (os.system, ('rm -rf /',))

malicious_data = pickle.dumps(Exploit())
# Send this to the vulnerable endpoint
```

**Fix:**
```python
import json

# Use JSON instead of pickle
data = request.args.get('data')
try:
    obj = json.loads(data)
    return str(obj)
except json.JSONDecodeError:
    return "Invalid data format", 400
```

**Alternative - Secure Pickle:**
```python
import hmac
import hashlib

# Sign pickle data
def secure_pickle_dumps(obj, secret_key):
    pickled = pickle.dumps(obj)
    signature = hmac.new(secret_key.encode(), pickled, hashlib.sha256).hexdigest()
    return pickled + signature.encode()

# Verify before unpickling
def secure_pickle_loads(data, secret_key):
    pickled = data[:-64]
    signature = data[-64:]
    expected_sig = hmac.new(secret_key.encode(), pickled, hashlib.sha256).hexdigest()
    
    if not hmac.compare_digest(signature.decode(), expected_sig):
        raise ValueError("Invalid signature")
    
    return pickle.loads(pickled)
```

---

### 3. Insecure MD5 Hashing (B303)
**Severity**: Medium  
**Confidence**: High  
**Location**: Line 78

**Vulnerable Code:**
```python
hashed = hashlib.md5(password.encode()).hexdigest()
return f"Hashed: {hashed}"
```

**Risk:**
- MD5 is cryptographically broken
- Vulnerable to collision attacks
- Fast to brute-force
- Not suitable for password hashing

**Fix - Use bcrypt:**
```python
import bcrypt

# Hash password
password = "user_password"
salt = bcrypt.gensalt()
hashed = bcrypt.hashpw(password.encode(), salt)

# Verify password
if bcrypt.checkpw(password.encode(), hashed):
    print("Password correct")
```

**Fix - Use Argon2 (Best):**
```python
from argon2 import PasswordHasher

ph = PasswordHasher()

# Hash password
hashed = ph.hash("user_password")

# Verify password
try:
    ph.verify(hashed, "user_password")
    print("Password correct")
except:
    print("Password incorrect")
```

**Fix - Use SHA256 (Minimum):**
```python
import hashlib
import os

# Add salt
salt = os.urandom(32)
password = "user_password"

# Hash with salt
hashed = hashlib.pbkdf2_hmac(
    'sha256',
    password.encode(),
    salt,
    100000  # iterations
)
```

---

## Remediation Summary

| Issue | Severity | Fix Priority | Recommended Action |
|-------|----------|--------------|-------------------|
| Flask Debug Mode | HIGH | CRITICAL | Disable in production |
| Pickle Deserialization | MEDIUM | HIGH | Use JSON instead |
| MD5 Hashing | MEDIUM | HIGH | Use bcrypt/Argon2 |

---

## Secure Code Example

Here's a secure version of the vulnerable code:
```python
from flask import Flask, request, jsonify
import bcrypt
import json
import os

app = Flask(__name__)

@app.route('/data')
def handle_data():
    """Secure data handling"""
    try:
        # Use JSON instead of pickle
        data_str = request.args.get('data', '{}')
        data = json.loads(data_str)
        return jsonify(data)
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON'}), 400

@app.route('/hash')
def hash_password():
    """Secure password hashing"""
    password = request.args.get('password', '')
    
    if not password:
        return jsonify({'error': 'Password required'}), 400
    
    # Use bcrypt
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    
    return jsonify({
        'hashed': hashed.decode(),
        'algorithm': 'bcrypt'
    })

if __name__ == '__main__':
    # Secure configuration
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    app.run(
        host='127.0.0.1',  # Bind to localhost only
        port=5000,
        debug=debug_mode
    )
```

---

## CI/CD Integration

Add Bandit to your CI pipeline:
```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  security:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Bandit
        run: |
          pip install bandit
          bandit -r . -f json -o bandit-report.json
      - name: Upload results
        uses: actions/upload-artifact@v2
        with:
          name: bandit-report
          path: bandit-report.json
```

---

## Learning Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Bandit Documentation](https://bandit.readthedocs.io/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/latest/security/)
- [Python Security](https://python.readthedocs.io/en/stable/library/security_warnings.html)

EOF
