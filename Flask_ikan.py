from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_IP = os.path.join(BASE_DIR, "daftar_ip.txt")
FILE_DATA = os.path.join(BASE_DIR, "hasil_survei.txt")

def muat_ip():
    if os.path.exists(FILE_IP):
        with open(FILE_IP, "r") as f:
            return set(line.strip() for line in f)
    return set()

daftar_ip = muat_ip()

@app.route('/')
def home():
    return "<h1>Server Erii Aktif!</h1>"

@app.route('/survei')
def buka_survei():
    return send_from_directory(BASE_DIR, 'Fishvideo.html')

@app.route('/video-lucu')
def kirim_video():
    return send_from_directory(BASE_DIR, 'lucu.mp4')

@app.route('/save', methods=['POST'])
def save_data():
    user_ip = request.headers.get('X-Real-IP', request.remote_addr)
    if user_ip in daftar_ip:
        return jsonify({"message": "Sudah isi"}), 403
    
    data = request.json
    tahun = data.get('tahun')
    sistem = data.get('sistem')
    
    with open(FILE_IP, "a") as f:
        f.write(f"{user_ip}\n")
    daftar_ip.add(user_ip)
    
    with open(FILE_DATA, "a") as f:
        f.write(f"Tahun: {tahun} | Sistem: {sistem}\n")
        
    return jsonify({"message": "Berhasil"}), 200

@app.route('/view')
def lihat_hasil():
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r") as f:
            isi = f.read()
        return f"<pre>{isi}</pre>"
    else:
        return "Belum ada data yang masuk."
