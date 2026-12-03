import os
from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)

# Needed for sessions (remembering who is logged in).
# For a real site, set the SECRET_KEY environment variable to a long random string.
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-me')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///user.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        return render_template('contact.html', sent=True)
    return render_template('contact.html')

@app.route('/logIn', methods=['GET', 'POST'])
def logIn():
    # Already logged in: show who you're signed in as, with a log out button.
    if 'user_id' in session:
        return render_template('logIn.html', signed_in=True)

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()

        if user is None or not user.check_password(password):
            return render_template('logIn.html', error='Incorrect username or password.'), 401

        session['user_id'] = user.id
        session['username'] = user.username
        return redirect(url_for('home'))

    return render_template('logIn.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    # You have to log out before you can make a new account.
    if 'user_id' in session:
        return render_template('logIn.html', show_register=True, must_log_out=True), 403

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if User.query.filter_by(username=username).first():
            return render_template('logIn.html', error='Username taken.'), 400

        user = User(username=username)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('logIn'))
    return render_template('logIn.html', show_register=True)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)