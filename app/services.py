import os
from app.models import HunyuanVideoModel
from app.utils import save_video_to_cache

def generate_video(image_path, prompt):
    model = HunyuanVideoModel()
    video_path = model.generate(image_path, prompt)

    final_path = save_video_to_cache(video_path)

    return final_path
