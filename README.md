# Simple Calculator

A beginner-friendly Flask web app for:
- Simple Interest: (P × R × T) / 100
- Area of a Circle: π × r²
- Percentage: (Obtained / Total) × 100

## Run locally
1. Install Python.
2. Open terminal in this project folder.
3. Run `python -m venv venv`
4. Activate it:
   - Windows PowerShell: `venv\\Scripts\\Activate.ps1`
   - Windows CMD: `venv\\Scripts\\activate.bat`
5. Install dependencies: `pip install -r requirements.txt`
6. Start: `python app.py`
7. Open http://127.0.0.1:5000

## Deploy to Render
- Push this folder to GitHub.
- On Render, create **New → Web Service** and connect the repository.
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Runtime: Python 3.
