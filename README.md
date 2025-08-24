# Image Captioning Model with Observer Personas

This project is a modern web application for image captioning using advanced vision-language models (BLIP/BLIP2) and persona-based style transfer (GPT-2). Users can upload images, select a model, and choose an observer persona (historian, philosopher, poet, baby, teacher, woman, man, general) to generate contextually relevant captions.

## Features
- Upload images and generate captions using BLIP or BLIP2
- Select observer personas for stylized captions (historian, philosopher, poet, etc.)
- Persona-based style transfer using GPT-2
- Elegant, modern React frontend
- Flask backend with HuggingFace transformers
- Easy to extend with your own models or prompts

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js & npm
- Git

### Backend Setup
1. Install dependencies:
   ```bash
   pip install flask flask_cors transformers torch pillow
   ```
2. Run the backend:
   ```bash
   python backend/app.py
   ```

### Frontend Setup
1. Install dependencies:
   ```bash
   npm install
   ```
2. Start the frontend:
   ```bash
   npm run dev
   ```

### Usage
- Open the frontend in your browser (usually http://localhost:5173)
- Upload an image, select a model and observer persona
- View the generated caption and stylized output

## Project Structure
- `backend/app.py`: Flask backend, BLIP/BLIP2, GPT-2, persona logic
- `src/`: React frontend
- `vite.config.js`: Proxy configuration
- `test_images/`: Sample images for testing

## Extending the Project
- Add new observer personas by updating the prompts in `app.py`
- Fine-tune or replace models for improved captioning or style transfer
- Deploy backend and frontend for production use

## License
This project is for educational and research purposes.

---

Created by Kartikey Malkani
