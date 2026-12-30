from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Mengizinkan akses HTTP dari Frontend

# Data hardcoded berbasis Dictionary / JSON (tanpa database)
users = [
    {"id": 1, "nama": "Afief Amar Purnomo", "nim": "103112430067", "role": "Backend & Cloud"},
    {"id": 2, "nama": "M. Omar Nadiv", "nim": "103112430063", "role": "System Analyst"},
    {"id": 3, "nama": "Yossika Putra Erlangga", "nim": "103112430026", "role": "Frontend & UI/UX"},
    {"id": 4, "nama": "Taufik Hafit Zakaria", "nim": "103112430093", "role": "Cloud Architect"},
]

courses = [
    {"id": "CAK3EAB3", "nama": "Komputasi Awan dan Terdistribusi", "dosen": "Pak Ipam"},
    {"id": "IF301", "nama": "Pemrograman Web", "dosen": "Dosen Pengampu"},
    {"id": "IF302", "nama": "Keamanan Informasi", "dosen": "Dosen Pengampu"},
]

tasks = [
    {
        "id": 1,
        "judul": "Konsep, 3 Entitas JSON & Tabel Fitur",
        "mata_kuliah": "CAK3EAB3",
        "penanggung_jawab": "Yossika Putra E.",
        "prioritas": "High",
        "status": "Done",
    },
    {
        "id": 2,
        "judul": "Implementasi Backend HTTP JSON API",
        "mata_kuliah": "CAK3EAB3",
        "penanggung_jawab": "Afief Amar P.",
        "prioritas": "High",
        "status": "In Progress",
    },
    {
        "id": 3,
        "judul": "Setup EC2 Linux & Bash Script",
        "mata_kuliah": "CAK3EAB3",
        "penanggung_jawab": "Afief Amar P.",
        "prioritas": "Medium",
        "status": "To Do",
    },
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "CampusTask Backend API aktif (Kelompok gajahsemut)"}), 200


@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


@app.route("/api/courses", methods=["GET"])
def get_courses():
    return jsonify(courses), 200


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks), 200


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    new_id = max([t["id"] for t in tasks], default=0) + 1
    new_task = {
        "id": new_id,
        "judul": data.get("judul", "Tugas Baru"),
        "mata_kuliah": data.get("mata_kuliah", "CAK3EAB3"),
        "penanggung_jawab": data.get("penanggung_jawab", "Anggota"),
        "prioritas": data.get("prioritas", "Medium"),
        "status": data.get("status", "To Do"),
    }
    tasks.append(new_task)
    return jsonify(new_task), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    for t in tasks:
        if t["id"] == task_id:
            t["judul"] = data.get("judul", t["judul"])
            t["mata_kuliah"] = data.get("mata_kuliah", t["mata_kuliah"])
            t["penanggung_jawab"] = data.get("penanggung_jawab", t["penanggung_jawab"])
            t["prioritas"] = data.get("prioritas", t["prioritas"])
            t["status"] = data.get("status", t["status"])
            return jsonify(t), 200
    return jsonify({"error": "Tugas tidak ditemukan"}), 404


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message": f"Tugas ID {task_id} berhasil dihapus"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)