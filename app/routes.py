from flask import Blueprint, render_template, request, flash, redirect, url_for
import os
import math

main_bp = Blueprint('main', __name__)

# Use a history file under the project working directory
HISTORY_FILE = os.path.join(os.getcwd(), "history", "history.txt")

def save_history(expression, result):
    os.makedirs(os.path.dirname(HISTORY_FILE), exist_ok=True)
    with open(HISTORY_FILE, "a") as f:
        f.write(f"{expression} = {result}\n")

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r") as f:
        return f.read().splitlines()

@main_bp.route('/')
def home():
    return "Welcome to your complex Flask app in Docker!"
    
@main_bp.route('/add/<int:a>/<int:b>')
def add(a, b):
    return f"{a} + {b} = {a + b}"

@main_bp.route('/subtract/<int:a>/<int:b>')
def subtract(a, b):
    return f"{a} - {b} = {a - b}"

@main_bp.route('/multiply/<int:a>/<int:b>')
def multiply(a, b):
    return f"{a} * {b} = {a * b}"

@main_bp.route('/divide/<int:a>/<int:b>')
def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return f"{a} / {b} = {a / b}"

def calculate(a, b, op):
    try:
        a = float(a)
        b = float(b) if b is not None and b != '' else None

        if op == 'add':
            return a + b
        elif op == 'subtract':
            return a - b
        elif op == 'multiply':
            return a * b
        elif op == 'divide':
            if b == 0:
                return "Error: Division by zero!"
            return a / b
        elif op == 'power':
            return math.pow(a, b)
        elif op == 'sqrt':
            if a < 0:
                return "Error: Negative number for sqrt"
            return math.sqrt(a)
    except (ValueError, TypeError):
        return "Error: Invalid input"

@main_bp.route('/calculator', methods=['GET', 'POST'])
def calculator():
    result = None
    expression = ''
    if request.method == 'POST':
        a = request.form.get('a')
        b = request.form.get('b')
        op = request.form.get('op')
        expression = f"{a} {op} {b}"
        result = calculate(a, b, op)
        if isinstance(result, str) and result.startswith("Error"):
            flash(result)
            return redirect(url_for('main.calculator'))
        # Save to history file if no error
        save_history(expression, result)
    
    history = load_history()
    return render_template('calculator.html', result=result, history=history)

@main_bp.route('/health')
def health():
    return "OK", 200
