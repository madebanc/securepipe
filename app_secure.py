#!/usr/bin/env python3
"""
Secure Flask Application - Fixed Version
Addresses Bandit security findings
"""

from flask import Flask, request, jsonify
import bcrypt
import json
import os
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Secure configuration
app.config['DEBUG'] = False
app.config['TESTING'] = False

@app.route('/')
def index():
    return jsonify({
        'status': 'running',
        'version': '2.0',
        'security': 'hardened'
    })

@app.route('/data', methods=['GET'])
def handle_data():
    """
    Secure data handling using JSON instead of pickle
    FIX: B301 - Removed pickle.loads()
    """
    try:
        data_str = request.args.get('data', '{}')
        
        # Validate input length
        if len(data_str) > 10000:
            return jsonify({'error': 'Data too large'}), 400
        
        # Use JSON instead of pickle
        data = json.loads(data_str)
        
        logger.info(f"Data processed successfully")
        return jsonify({'result': data})
        
    except json.JSONDecodeError as e:
        logger.warning(f"Invalid JSON: {e}")
        return jsonify({'error': 'Invalid JSON format'}), 400
    except Exception as e:
        logger.error(f"Error processing data: {e}")
        return jsonify({'error': 'Processing error'}), 500

@app.route('/hash', methods=['POST'])
def hash_password():
    """
    Secure password hashing using bcrypt
    FIX: B303 - Replaced MD5 with bcrypt
    """
    try:
        data = request.get_json()
        password = data.get('password', '')
        
        if not password:
            return jsonify({'error': 'Password required'}), 400
        
        if len(password) < 8:
            return jsonify({'error': 'Password too short'}), 400
        
        # Use bcrypt instead of MD5
        salt = bcrypt.gensalt(rounds=12)
        hashed = bcrypt.hashpw(password.encode(), salt)
        
        logger.info("Password hashed successfully")
        return jsonify({
            'hash': hashed.decode(),
            'algorithm': 'bcrypt',
            'rounds': 12
        })
        
    except Exception as e:
        logger.error(f"Hashing error: {e}")
        return jsonify({'error': 'Hashing failed'}), 500

@app.route('/verify', methods=['POST'])
def verify_password():
    """Verify password against hash"""
    try:
        data = request.get_json()
        password = data.get('password', '')
        hash_str = data.get('hash', '')
        
        if not password or not hash_str:
            return jsonify({'error': 'Password and hash required'}), 400
        
        # Verify with bcrypt
        is_valid = bcrypt.checkpw(password.encode(), hash_str.encode())
        
        return jsonify({
            'valid': is_valid,
            'message': 'Password valid' if is_valid else 'Password invalid'
        })
        
    except Exception as e:
        logger.error(f"Verification error: {e}")
        return jsonify({'error': 'Verification failed'}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # FIX: B201 - Secure production configuration
    # Only enable debug in development environment
    env = os.environ.get('FLASK_ENV', 'production')
    debug_mode = env == 'development'
    
    if debug_mode:
        logger.warning("Running in DEBUG mode - NOT FOR PRODUCTION!")
    
    app.run(
        host='127.0.0.1',  # Bind to localhost only
        port=int(os.environ.get('PORT', 5000)),
        debug=debug_mode
    )
EOF
