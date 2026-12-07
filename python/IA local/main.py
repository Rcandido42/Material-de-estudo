import os
import sqlite3
import requests
from pathlib import Path
from datatime import datetime
import json
from pydantic import BaseModel

Nome_IA="Frontex"
Modelo = "qwen0.5:7b"

def get_current_time():
    now = datetime.now()
    return now

def save_to_database(data):
    db_path = Path("database.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS data (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT, temperature REAL, timestamp TEXT)''')
    cursor.execute('''INSERT INTO data (content, temperature, timestamp) VALUES (?, ?, ?)''', (data['content'], data['temperature'], data['timestamp']))
    conn.commit()
    conn.close()

def send_to_api(data):
    api_url = "https://api.example.com/endpoint"
    headers = {"Content-Type": "application/json"}
    response = requests.post(api_url, headers=headers, data=json.dumps(data))
    return response

def process_data(content, temperature):
    timestamp = get_current_time().isoformat()
    data = {
        "content": content,
        "temperature": temperature,
        "timestamp": timestamp
    }
    return data

def main():
    content = "Sample content"
    temperature = 25.0
    data = process_data(content, temperature)
    save_to_database(data)
    response = send_to_api(data)

def if __name__ == "__main__":
    main()