from flask import Blueprint, jsonify, request, render_template
import os
from datetime import datetime

# Import Caesar cipher functions
from backend.ciphers.caesar import encrypt as caesar_encrypt, decrypt as caesar_decrypt
from backend.analysis.frequency_analysis import analyze_frequency
from backend.analysis.entropy_calculator import calculate_letter_entropy
from backend.analysis.keyspace_estimator import estimate_keyspace, get_keyspace_description
from backend.analysis.cipher_strength import evaluate_strength
from backend.visualization.frequency_charts import generate_frequency_chart

# Create cipher blueprint
cipher_bp = Blueprint('cipher', __name__)


@cipher_bp.route('/test')
def test():
    """Test endpoint to verify cipher blueprint is registered"""
    return jsonify({
        'blueprint': 'cipher',
        'status': 'working',
        'message': 'Cipher blueprint is successfully registered',
        'available_ciphers': [
            'caesar',
            'vigenere',
            'playfair',
            'rail-fence',
            'monoalphabetic',
            'rot13'
        ]
    })


# Caesar Cipher - FULLY IMPLEMENTED
@cipher_bp.route('/caesar', methods=['GET', 'POST'])
def caesar():
    """Caesar cipher endpoint - IMPLEMENTED"""
    if request.method == 'GET':
        # Render the Caesar cipher page
        return render_template('ciphers/caesar.html')
    
    # POST request - process encryption
    try:
        data = request.get_json()
        plaintext = data.get('plaintext', '')
        shift = data.get('shift', 0)
        
        # Validate inputs
        if not plaintext:
            return jsonify({'error': 'Plaintext is required'}), 400
        
        try:
            shift = int(shift)
        except (ValueError, TypeError):
            return jsonify({'error': 'Shift must be a valid integer'}), 400
        
        # Encrypt using Caesar cipher
        ciphertext = caesar_encrypt(plaintext, shift)
        
        # Perform frequency analysis
        frequency = analyze_frequency(ciphertext)
        
        # Calculate entropy
        entropy = calculate_letter_entropy(ciphertext)
        
        # Get keyspace information
        keyspace = estimate_keyspace('caesar')
        keyspace_desc = get_keyspace_description('caesar')
        
        # Evaluate cipher strength
        strength_eval = evaluate_strength('caesar', ciphertext)
        
        # Generate frequency chart
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        chart_filename = f'caesar_frequency_{timestamp}.png'
        chart_path = os.path.join('outputs', 'charts', 'frequency', chart_filename)
        
        # Ensure absolute path for saving
        abs_chart_path = os.path.abspath(chart_path)
        generate_frequency_chart(frequency, abs_chart_path)
        
        # Return relative path for web access
        web_chart_path = f'/static/../{chart_path}'.replace('\\', '/')
        
        # Prepare response
        response = {
            'success': True,
            'plaintext': plaintext,
            'ciphertext': ciphertext,
            'shift': shift,
            'analysis': {
                'entropy': round(entropy, 2),
                'keyspace': keyspace,
                'keyspace_description': keyspace_desc,
                'attack_feasibility': strength_eval['attack_feasibility'],
                'strength_rating': strength_eval['strength_rating']
            },
            'frequency': frequency,
            'chart_path': chart_path.replace('\\', '/')
        }
        
        return jsonify(response)
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


# Placeholder routes for other ciphers
@cipher_bp.route('/vigenere', methods=['GET', 'POST'])
def vigenere():
    """Vigenère cipher endpoint - to be implemented"""
    return jsonify({
        'cipher': 'vigenere',
        'status': 'placeholder',
        'message': 'Vigenère cipher endpoint - implementation pending'
    })


@cipher_bp.route('/playfair', methods=['GET', 'POST'])
def playfair():
    """Playfair cipher endpoint - to be implemented"""
    return jsonify({
        'cipher': 'playfair',
        'status': 'placeholder',
        'message': 'Playfair cipher endpoint - implementation pending'
    })


@cipher_bp.route('/rail-fence', methods=['GET', 'POST'])
def rail_fence():
    """Rail Fence cipher endpoint - to be implemented"""
    return jsonify({
        'cipher': 'rail-fence',
        'status': 'placeholder',
        'message': 'Rail Fence cipher endpoint - implementation pending'
    })


@cipher_bp.route('/monoalphabetic', methods=['GET', 'POST'])
def monoalphabetic():
    """Monoalphabetic cipher endpoint - to be implemented"""
    return jsonify({
        'cipher': 'monoalphabetic',
        'status': 'placeholder',
        'message': 'Monoalphabetic cipher endpoint - implementation pending'
    })


@cipher_bp.route('/rot13', methods=['GET', 'POST'])
def rot13():
    """ROT13 cipher endpoint - to be implemented"""
    return jsonify({
        'cipher': 'rot13',
        'status': 'placeholder',
        'message': 'ROT13 cipher endpoint - implementation pending'
    })
