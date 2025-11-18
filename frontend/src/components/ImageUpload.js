import React from 'react';

function ImageUpload({ onImageChange }) {
  const handleChange = (event) => {
    if (onImageChange) onImageChange(event.target.files[0]);
  };

  return (
    <div>
      <input type="file" accept="image/*" onChange={handleChange} />
    </div>
  );
}

export default ImageUpload;
