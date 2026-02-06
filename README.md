# CRYPTEXA

A Flask-based web application for classical cryptography, cipher analysis, and steganography.

## Features

- **Classical Ciphers**: Caesar, Monoalphabetic, Vigenère, Playfair, Rail Fence, ROT13
- **Cipher Analysis**: Frequency analysis, entropy calculation, keyspace estimation, strength evaluation
- **Steganography**: Text (zero-width Unicode) and Image (LSB technique)
- **Visual Analytics**: Automated chart generation for analysis results
- **Security Reports**: Auto-generated TXT and PDF reports

## Project Structure

```
CRYPTEXA/
├── backend/          # All backend logic (ciphers, analysis, steganography, routes)
├── static/           # Frontend assets (CSS, JavaScript, images)
├── templates/        # HTML templates (Jinja2)
├── uploads/          # Temporary user uploads
├── outputs/          # Generated charts, reports, and steganography outputs
└── tests/            # Unit tests
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python app.py
   ```

3. Access the application at `http://localhost:5000`

## Technology Stack

- **Backend**: Python, Flask
- **Frontend**: HTML, CSS, JavaScript
- **Visualization**: Matplotlib, Seaborn
- **Reports**: ReportLab (PDF), plain text

## Academic Project

This is an academic cybersecurity project demonstrating classical cryptography algorithms, cipher strength analysis, and steganography techniques.
