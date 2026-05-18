from flask import Flask, render_template, request, redirect, url_for, make_response
import sqlite3

app = Flask(__name__)

# Database Connection
def get_db_connection():

    conn = sqlite3.connect('coffee_shop.db')

    conn.row_factory = sqlite3.Row

    return conn

# Create Table + Insert Data
def init_db():

    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            votes INTEGER DEFAULT 0
        )
    ''')

    # Check if data already exists
    count = conn.execute(
        'SELECT COUNT(*) FROM menu'
    ).fetchone()[0]

    # Insert sample coffees only once
    if count == 0:

        coffees = [

            ('Espresso', 0),
            ('Latte', 0),
            ('Cappuccino', 0)

        ]

        conn.executemany(
            'INSERT INTO menu(name, votes) VALUES (?, ?)',
            coffees
        )

    conn.commit()
    conn.close()

# Run database setup
init_db()

@app.route('/')
def index():

    conn = get_db_connection()

    coffees = conn.execute(
        'SELECT * FROM menu'
    ).fetchall()

    conn.close()

    return render_template(
        'index.html',
        coffees=coffees
    )

@app.route('/coffee/<int:coffee_id>')
def coffee_detail(coffee_id):

    conn = get_db_connection()

    coffee = conn.execute(
        'SELECT * FROM menu WHERE id = ?',
        (coffee_id,)
    ).fetchone()

    conn.close()

    return render_template(
        'detail.html',
        coffee=coffee
    )

@app.route('/vote/<int:coffee_id>', methods=['POST'])
def vote(coffee_id):

    cookie_name = f'voted_{coffee_id}'

    if request.cookies.get(cookie_name):

        return """
            <h3>You have already voted!</h3>
            <a href='/'>Go Back</a>
        """

    conn = get_db_connection()

    conn.execute(
        'UPDATE menu SET votes = votes + 1 WHERE id = ?',
        (coffee_id,)
    )

    conn.commit()
    conn.close()

    resp = make_response(
        redirect(
            url_for(
                'coffee_detail',
                coffee_id=coffee_id
            )
        )
    )

    resp.set_cookie(
        cookie_name,
        'true',
        max_age=60*60*24
    )

    return resp

if __name__ == '__main__':
    app.run(debug=True)