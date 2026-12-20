from flask import Flask, request, jsonify
import pymysql
import os
import uuid
import boto3
from werkzeug.utils import secure_filename

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        port=3306,
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "CodeNotes backend is running"})

@app.route("/api/notes", methods=["GET"])
def get_notes():
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM notes ORDER BY created_at DESC"
            )
            notes = cursor.fetchall()
        return jsonify(notes)
    finally:
        connection.close()

@app.route("/api/notes", methods=["POST"])
def create_note():
    data = request.get_json()

    title = data.get("title", "").strip()
    description = data.get("description", "").strip()
    language = data.get("language", "Other").strip()

    if not title or not description:
        return jsonify({"error": "Title and description are required"}), 400

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO notes (title, description, language) VALUES (%s, %s, %s)",
                (title, description, language)
            )
            note_id = cursor.lastrowid
        connection.commit()
        return jsonify({"message": "Note saved successfully", "id": note_id}), 201
    finally:
        connection.close()


@app.route("/api/upload", methods=["POST"])
def upload_file():
    uploaded_file = request.files.get("file")

    if not uploaded_file or not uploaded_file.filename:
        return jsonify({"error": "Please select a file"}), 400

    filename = secure_filename(uploaded_file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    key = f"uploads/{uuid.uuid4().hex}_{filename}"

    try:
        s3 = boto3.client("s3", region_name="ap-south-1")
        s3.upload_fileobj(
            uploaded_file,
            "notes-uploads-bucket-2026-practice",
            key,
            ExtraArgs={
                "ContentType": uploaded_file.content_type or "application/octet-stream"
            }
        )

        return jsonify({
            "message": "File uploaded successfully",
            "key": key,
            "url": f"https://files.sharvari.cloud/{key}"
        }), 201

    except Exception:
        app.logger.exception("S3 file upload failed")
        return jsonify({"error": "File upload failed. Please check server logs."}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
