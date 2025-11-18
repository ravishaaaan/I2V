import React, { useState } from 'react';
import ImageUpload from './components/ImageUpload';
import PromptInput from './components/PromptInput';
import VideoPlayer from './components/VideoPlayer';
import api from './services/api';

function App() {
  const [videoUrl, setVideoUrl] = useState('');

  const handleGenerate = async (imageFile, prompt) => {
    const formData = new FormData();
    formData.append('image', imageFile);
    formData.append('prompt', prompt);

    const response = await api.post('/generate', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });

    setVideoUrl(response.data.videoPath);
  };

  return (
    <div className="App">
      <h1>I2V Video Generator</h1>
      <ImageUpload />
      <PromptInput onGenerate={handleGenerate} />
      {videoUrl && <VideoPlayer videoUrl={videoUrl} />}
    </div>
  );
}

export default App;
