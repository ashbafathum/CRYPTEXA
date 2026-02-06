from flask import Blueprint, jsonify, request, render_template

# Import Cipher implementations
from backend.ciphers import caesar as caesar_cipher
from backend.ciphers import monoalphabetic as mono_cipher
from backend.ciphers import vigenere as vigenere_cipher
from backend.ciphers import playfair as playfair_cipher
from backend.ciphers import rail_fence as rail_cipher
from backend.ciphers import rot13 as rot13_cipher

# Create cipher blueprint
cipher_bp = Blueprint('cipher', __name__)

@cipher_bp.route('/test')
def test():
    """Test endpoint to verify cipher blueprint is registered"""
    return jsonify({
        'blueprint': 'cipher',
        'status': 'working',
        'message': 'Cipher blueprint is successfully registered',
        'available_ciphers': ['caesar', 'vigenere', 'playfair', 'rail-fence', 'monoalphabetic', 'rot13']
    })

def process_cipher_request(cipher_module, template_name, required_key=True):
    """
    Helper function to handle cipher requests standardized across all ciphers.
    """
    if request.method == 'GET':
        return render_template(f'ciphers/{template_name}')
    
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        mode = data.get('mode', 'encrypt')
        key = data.get('key')
        
        if not plaintext:
            return jsonify({'error': 'Plaintext is required'}), 400
            
        if required_key and key is None:
             return jsonify({'error': 'Key/Shift/Rails is required'}), 400

        # Select function
        func = cipher_module.encrypt if mode == 'encrypt' else cipher_module.decrypt
        
        # Call function
        if required_key:
            result = func(plaintext, key)
        else:
            result = func(plaintext) # For ROT13
            
        return jsonify({
            'success': True,
            'result': result,
            'mode': mode
        })
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f"An error occurred: {str(e)}"}), 500

# --- Cipher Routes ---

@cipher_bp.route('/caesar', methods=['GET', 'POST'])
def caesar():
    return process_cipher_request(caesar_cipher, 'caesar.html')

@cipher_bp.route('/monoalphabetic', methods=['GET', 'POST'])
def monoalphabetic():
    return process_cipher_request(mono_cipher, 'monoalphabetic.html')

@cipher_bp.route('/vigenere', methods=['GET', 'POST'])
def vigenere():
    return process_cipher_request(vigenere_cipher, 'vigenere.html')

@cipher_bp.route('/playfair', methods=['GET', 'POST'])
def playfair():
    return process_cipher_request(playfair_cipher, 'playfair.html')

@cipher_bp.route('/rail-fence', methods=['GET', 'POST'])
def rail_fence():
    return process_cipher_request(rail_cipher, 'rail_fence.html')

@cipher_bp.route('/rot13', methods=['GET', 'POST'])
def rot13():
    return process_cipher_request(rot13_cipher, 'rot13.html', required_key=False)

