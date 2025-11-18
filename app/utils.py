import os
import shutil

def save_video_to_cache(video_path):
    cache_dir = os.path.join('static', 'videos')
    if not os.path.exists(cache_dir):
        os.makedirs(cache_dir)
    dest = os.path.join(cache_dir, os.path.basename(video_path))
    # If the file is already in the destination, just return the path
    if os.path.abspath(video_path) == os.path.abspath(dest):
        return dest
    shutil.move(video_path, dest)
    return dest
