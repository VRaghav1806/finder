from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('locations.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS locations
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  latitude REAL NOT NULL,
                  longitude REAL NOT NULL,
                  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index_osm.html')

@app.route('/update_location', methods=['POST'])
def update_location():
    data = request.json
    name = data.get('name')
    lat = data.get('latitude')
    lng = data.get('longitude')
    
    conn = sqlite3.connect('locations.db')
    c = conn.cursor()
    c.execute('DELETE FROM locations WHERE name = ?', (name,))
    c.execute('INSERT INTO locations (name, latitude, longitude) VALUES (?, ?, ?)',
              (name, lat, lng))
    conn.commit()
    conn.close()
    
    return jsonify({'status': 'success'})

@app.route('/get_locations')
def get_locations():
    conn = sqlite3.connect('locations.db')
    c = conn.cursor()
    c.execute('SELECT name, latitude, longitude FROM locations')
    locations = [{'name': row[0], 'lat': row[1], 'lng': row[2]} for row in c.fetchall()]
    conn.close()
    
    return jsonify(locations)

@app.route('/delete_location', methods=['POST'])
def delete_location():
    data = request.json
    name = data.get('name')
    
    conn = sqlite3.connect('locations.db')
    c = conn.cursor()
    c.execute('DELETE FROM locations WHERE name = ?', (name,))
    conn.commit()
    conn.close()
    
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    import os
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)