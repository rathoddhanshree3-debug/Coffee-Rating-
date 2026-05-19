from flask import Flask, render_template, request, jsonify, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'coffee_secret_key'


# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


# DATABASE INIT
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # COFFEE TABLE
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            description TEXT,
            image TEXT,
            rating REAL,
            votes INTEGER DEFAULT 0
        )
    ''')

    # USERS TABLE
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            password TEXT
        )
    ''')

    # COMMENTS TABLE
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            coffee_id INTEGER,
            username TEXT,
            comment TEXT
        )
    ''')

    # INSERT DEFAULT COFFEES
    cursor.execute('SELECT COUNT(*) FROM coffees')
    count = cursor.fetchone()[0]

    if count == 0:
        coffees = [
            (
                'Espresso',
                'Strong and bold coffee for real coffee lovers.',
                'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?q=80&w=1000&auto=format&fit=crop',
                4.8,
                120
            ),
            (
                'Cappuccino',
                'Smooth creamy coffee with perfect foam balance.',
                'https://images.unsplash.com/photo-1509042239860-f550ce710b93?q=80&w=1000&auto=format&fit=crop',
                4.7,
                95
            ),
            (
                'Latte',
                'Rich espresso mixed with silky steamed milk.',
                'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?q=80&w=1000&auto=format&fit=crop',
                4.9,
                210
            )
        ]

        cursor.executemany(
            '''
            INSERT INTO coffees(name, description, image, rating, votes)
            VALUES (?, ?, ?, ?, ?)
            ''',
            coffees
        )

    conn.commit()
    conn.close()


# HOME PAGE
@app.route('/')
def home():
    conn = get_db_connection()

    coffees = conn.execute('SELECT * FROM coffees').fetchall()
    comments = conn.execute('SELECT * FROM comments').fetchall()

    total_votes = conn.execute(
        'SELECT SUM(votes) FROM coffees'
    ).fetchone()[0]

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees,
        comments=comments,
        total_votes=total_votes
    )


# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()

        conn.execute(
            '''
            INSERT INTO users(username, email, password)
            VALUES (?, ?, ?)
            ''',
            (username, email, password)
        )

        conn.commit()
        conn.close()

        return redirect('/login')

    return render_template('register.html')


# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()

        user = conn.execute(
            '''
            SELECT * FROM users
            WHERE email = ? AND password = ?
            ''',
            (email, password)
        ).fetchone()

        conn.close()

        if user:
            session['user'] = user['username']
            return redirect('/')

    return render_template('login.html')


# LOGOUT
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# VOTE API
@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):

    conn = get_db_connection()

    coffee = conn.execute(
        'SELECT * FROM coffees WHERE id = ?',
        (coffee_id,)
    ).fetchone()

    if coffee:

        new_votes = coffee['votes'] + 1

        conn.execute(
            '''
            UPDATE coffees
            SET votes = ?
            WHERE id = ?
            ''',
            (new_votes, coffee_id)
        )

        conn.commit()

        total_votes = conn.execute(
            'SELECT SUM(votes) FROM coffees'
        ).fetchone()[0]

        conn.close()

        return jsonify({
            'success': True,
            'votes': new_votes,
            'total_votes': total_votes
        })

    return jsonify({'success': False})


# COMMENT API
@app.route('/comment/<int:coffee_id>', methods=['POST'])
def comment(coffee_id):

    username = request.form['username']
    comment_text = request.form['comment']

    conn = get_db_connection()

    conn.execute(
        '''
        INSERT INTO comments(coffee_id, username, comment)
        VALUES (?, ?, ?)
        ''',
        (coffee_id, username, comment_text)
    )

    conn.commit()
    conn.close()

    return redirect('/')


# RUN APP
if __name__ == '__main__':
    init_db()
    app.run(debug=True)