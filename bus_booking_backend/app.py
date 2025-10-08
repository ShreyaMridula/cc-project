from flask import Flask, jsonify, request
from db_setup import conn, create_tables, get_cursor

app = Flask(__name__)
create_tables()
cursor = get_cursor()

@app.route('/users', methods=['GET'])
def get_users():
    cursor.execute("SELECT id, username, email FROM users")
    users = [{'id': row[0], 'username': row[1], 'email': row[2]} for row in cursor.fetchall()]
    return jsonify(users)

@app.route('/buses', methods=['GET'])
def get_buses():
    date_str = request.args.get('date')
    if date_str:
        query = "SELECT id, name, source, destination, seats FROM buses WHERE available_date = ?"
        cursor.execute(query, [date_str])
    else:
        query = "SELECT id, name, source, destination, seats FROM buses"
        cursor.execute(query)
    buses = [{'id': row[0], 'name': row[1], 'source': row[2], 'destination': row[3], 'seats': row[4]} for row in cursor.fetchall()]
    return jsonify(buses)

if __name__ == "__main__":
    app.run(debug=True)
