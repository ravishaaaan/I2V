import React, { useState } from 'react';

function PromptInput({ onGenerate }) {
  const [prompt, setPrompt] = useState('');
  const [imageFile, setImageFile] = useState(null);

  const handleImageChange = (file) => {
    setImageFile(file);
  };

  const handleSubmit = (event) => {
    event.preventDefault();
    onGenerate(imageFile, prompt);
  };

  return (
    <form onSubmit={handleSubmit}>
      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="Enter your prompt here"
        required
      />
      <button type="submit">Generate Video</button>
    </form>
  );
}

export default PromptInput;
