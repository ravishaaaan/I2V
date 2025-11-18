import React from 'react';

function VideoPlayer({ videoUrl }) {
  return (
    <div>
      <video controls style={{ maxWidth: '80%' }}>
        <source src={videoUrl} type="video/mp4" />
        Your browser does not support the video tag.
      </video>
      <a href={videoUrl} download>Download Video</a>
    </div>
  );
}

export default VideoPlayer;
