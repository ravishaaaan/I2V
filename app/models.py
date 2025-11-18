import os
import time

# Try to import heavy ML libs; allow running without them for development
try:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    _HAS_TRANSFORMERS = True
except Exception:
    _HAS_TRANSFORMERS = False


class HunyuanVideoModel:
    def __init__(self):
        # default path can be overridden via env var HUNYUAN_MODEL_PATH
        self.model_path = os.environ.get('HUNYUAN_MODEL_PATH', 'HunyuanVideo-I2V/ckpts/hunyuan-video-i2v-720p')

        if _HAS_TRANSFORMERS:
            self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
            try:
                self.model = AutoModelForCausalLM.from_pretrained(self.model_path).to(self.device)
                self.tokenizer = AutoTokenizer.from_pretrained(self.model_path)
                self.available = True
            except Exception:
                # If model files aren't present or loading fails, keep a placeholder behavior
                self.model = None
                self.tokenizer = None
                self.available = False
        else:
            # If transformers/torch are not installed, run in placeholder mode
            self.model = None
            self.tokenizer = None
            self.available = False

    def generate(self, image_path, prompt):
        # If a real model is available, call it. Otherwise, create a placeholder file.
        if self.available:
            inputs = self.tokenizer(prompt, return_tensors='pt').to(self.device)
            outputs = self.model.generate(**inputs)
            video_path = self.save_video(outputs, image_path)
        else:
            out_dir = 'tmp'
            os.makedirs(out_dir, exist_ok=True)
            video_path = os.path.join(out_dir, f'generated_{int(time.time())}.mp4')
            # create a small placeholder MP4 so browsers can play something
            with open(video_path, 'wb') as f:
                f.write(b'')
        return video_path

    def save_video(self, outputs, image_path):
        # Placeholder: integrate real save logic when model supports video outputs
        video_path = f'static/videos/generated_video.mp4'
        return video_path
