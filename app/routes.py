from flask import Blueprint, request, jsonify, send_from_directory
from app.services import generate_video
import os

api = Blueprint('api', __name__)

@api.route('/generate', methods=['POST'])
def generate():
    data = request.json
    image_path = data['imagePath']
    prompt = data['prompt']

    video_path = generate_video(image_path, prompt)

    return jsonify({'videoPath': video_path})

@api.route('/download/<path:filename>', methods=['GET'])
def download(filename):
    return send_from_directory(os.path.join('static', 'videos'), filename, as_attachment=True)
