from flask import Flask, request, jsonify
import redis
from minio import Minio
from minio.error import S3Error
import os

app = Flask(__name__)

# Redis connection
redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

# MinIO connection
minio_client = Minio(
    "localhost:9000",
    access_key=os.getenv("MINIO_ROOT_USER", "minioadmin"),
    secret_key=os.getenv("MINIO_ROOT_PASSWORD", "minioadmin"),
    secure=False
)

bucket_name = "flask-bucket"
if not minio_client.bucket_exists(bucket_name):
    minio_client.make_bucket(bucket_name)

@app.route("/")
def home():
    return "Flask + Redis + MinIO running in one container 🚀"

# Redis example
@app.route("/cache/<key>/<value>")
def set_cache(key, value):
    redis_client.set(key, value)
    return jsonify({key: value})

@app.route("/cache/<key>")
def get_cache(key):
    value = redis_client.get(key)
    return jsonify({key: value})

# MinIO example (upload)
@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return "No file uploaded", 400
    file = request.files["file"]
    minio_client.put_object(
        bucket_name,
        file.filename,
        file.stream,
        length=-1,
        part_size=10*1024*1024
    )
    return f"Uploaded {file.filename} to MinIO!", 200

# MinIO example (download URL)
@app.route("/download/<filename>")
def download_file(filename):
    try:
        url = minio_client.presigned_get_object(bucket_name, filename)
        return jsonify({"url": url})
    except S3Error as e:
        return str(e), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
