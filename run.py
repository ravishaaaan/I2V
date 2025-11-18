from flask import Flask, request, jsonify, render_template, send_from_directory
from app.services import generate_video
from flask_cors import CORS
import os
import uuid

# Create Flask app and enable CORS for development (allow all origins)
app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    # Accept multipart/form-data (from frontend) or JSON
    if request.content_type and request.content_type.startswith('multipart/'):
        image = request.files.get('image')
        prompt = request.form.get('prompt', '')
        if image:
            upload_dir = os.path.join('static', 'uploads')
            os.makedirs(upload_dir, exist_ok=True)
            filename = f"{uuid.uuid4().hex}_{image.filename}"
            image_path = os.path.join(upload_dir, filename)
            image.save(image_path)
        else:
            return jsonify({'error': 'No image uploaded'}), 400
    else:
        data = request.get_json(force=True)
        image_path = data.get('imagePath')
        prompt = data.get('prompt', '')

    video_path = generate_video(image_path, prompt)

    video_url = f"/static/videos/{os.path.basename(video_path)}"
    return jsonify({'videoPath': video_url})


@app.route('/download/<path:filename>', methods=['GET'])
def download(filename):
    return send_from_directory(os.path.join('static', 'videos'), filename, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
