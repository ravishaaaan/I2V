const path = require('path');

module.exports = {
  entry: './src/index.js',
  output: {
    path: path.resolve(__dirname, 'public'),
    filename: 'bundle.js'
  },
  module: {
    rules: [
      {
        test: /\.(js|jsx)$/,
        exclude: /node_modules/,
        use: {
          loader: 'babel-loader',
          options: {
            presets: ['@babel/preset-env', '@babel/preset-react']
          }
        }
      },
      {
        test: /\.css$/,
        use: ['style-loader', 'css-loader']
      }
    ]
  },
  resolve: {
    extensions: ['.js', '.jsx']
  },
  devServer: {
    static: path.join(__dirname, 'public'),
    compress: true,
    port: 9000,
    proxy: {
      // Proxy API requests to the Flask backend to avoid CORS during development
      '/generate': {
        target: 'http://localhost:5000',
        secure: false,
        changeOrigin: true
      },
      '/download': {
        target: 'http://localhost:5000',
        secure: false,
        changeOrigin: true
      }
    }
  }
};
