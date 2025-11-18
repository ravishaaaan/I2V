import axios from 'axios';

// Use a relative base URL so the webpack dev-server proxy (configured in
// `webpack.config.js`) forwards API requests to the Flask backend during dev.
const api = axios.create({
  baseURL: '/' // proxy to backend when running `npm start`
});

export default api;
