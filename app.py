# app.py
from flask import Flask, render_template, request, redirect, url_for, session

# Create the Flask app
app = Flask(__name__)

# This secret key is needed to keep the session data secure.
# Think of it as the special invisible ink for our wristbands.
app.secret_key = 'this-is-a-super-secret-key-for-the-lab'

# --- Route for the Home/Login Page ---
@app.route('/')
def home():
    # If the user is already logged in (has a wristband), send them to the dashboard.
    if 'username' in session:
        return redirect(url_for('dashboard'))
    # Otherwise, show them the login page.
    return render_template('login.html')

# --- Route to Handle the Login Form ---
# This is our "Ticket Booth"
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # For this demo, we'll use a hardcoded username and password.
        # In a real app, you would check this against a database.
        if request.form['username'] == 'admin' and request.form['password'] == 'password':
            # If the login is correct, give the user a "wristband" (session).
            session['username'] = request.form['username']
            return redirect(url_for('dashboard'))
        else:
            # If login is incorrect, just show the login page again.
            return render_template('login.html')
    return render_template('login.html')


# --- Route for the Secret Dashboard ---
# This is our "Ride Entrance" that requires a wristband.
@app.route('/dashboard')
def dashboard():
    # Check if the user has a "wristband" (is logged in).
    if 'username' in session:
        # If they do, show them the dashboard.
        user = session['username']
        return render_template('dashboard.html', username=user)
    else:
        # If they don't have a wristband, send them back to the login page.
        return redirect(url_for('login'))


# --- Route for Logging Out ---
# This is our "Exit Gate".
@app.route('/logout')
def logout():
    # Take away the user's "wristband" (remove their username from the session).
    session.pop('username', None)
    return redirect(url_for('login'))


# --- This line makes the app run ---
if __name__ == '__main__':
    app.run(debug=True)