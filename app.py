from flask import Flask, render_template, jsonify
from config import Config

# Import blueprints from backend.routes
from backend.routes.cipher_routes import cipher_bp
from backend.routes.analysis_routes import analysis_bp
from backend.routes.stego_routes import stego_bp
from backend.routes.report_routes import report_bp


def create_app(config_class=Config):
    """
    Application factory pattern for Flask application.
    Creates and configures the Flask app with all blueprints.
    """
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Register blueprints with URL prefixes
    app.register_blueprint(cipher_bp, url_prefix='/cipher')
    app.register_blueprint(analysis_bp, url_prefix='/analysis')
    app.register_blueprint(stego_bp, url_prefix='/stego')
    app.register_blueprint(report_bp, url_prefix='/report')
    
    # Root route - renders homepage
    @app.route('/')
    def index():
        """Homepage route"""
        return render_template('index.html')
    
    # Health check endpoint
    @app.route('/health')
    def health():
        """Health check endpoint to verify app is running"""
        return jsonify({
            'status': 'healthy',
            'message': 'Flask application is running',
            'blueprints': [
                'cipher_bp (/cipher)',
                'analysis_bp (/analysis)',
                'stego_bp (/stego)',
                'report_bp (/report)'
            ]
        })
    
    return app


if __name__ == '__main__':
    app = create_app()
    print("Starting Flask application...")
    print("Available routes:")
    print("  - / (Homepage)")
    print("  - /health (Health check)")
    print("  - /cipher/* (Cipher operations)")
    print("  - /analysis/* (Analysis operations)")
    print("  - /stego/* (Steganography operations)")
    print("  - /report/* (Report operations)")
    app.run(debug=True, host='0.0.0.0', port=5000)
