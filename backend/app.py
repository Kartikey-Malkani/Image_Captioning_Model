# Backend for image captioning using BLIP (HuggingFace)
# Install dependencies: pip install flask transformers torch pillow

# Backend for image captioning with multiple models and observer perspectives
# Install dependencies: pip install flask transformers torch pillow
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration, Blip2Processor, Blip2ForConditionalGeneration, pipeline
import io



app = Flask(__name__)
CORS(app)

# Load text generation pipeline (GPT-2)
text_gen = pipeline("text-generation", model="gpt2")

# Load models
MODELS = {
    "blip": {
        "processor": BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base"),
        "model": BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    },
    "blip2": {
        "processor": Blip2Processor.from_pretrained("Salesforce/blip2-opt-2.7b"),
        "model": Blip2ForConditionalGeneration.from_pretrained("Salesforce/blip2-opt-2.7b")
    }
}

observer_templates = {
    "historian": "From a historian's eyes: {caption} This scene echoes the ancient civilizations that flourished by rivers, shaping the course of history.",
    "philosopher": "A philosopher might ponder: {caption} Is this tranquil view a reflection of inner peace or the fleeting nature of existence?",
    "baby": "A little baby would say: {caption} Wow! Water and big hills! So pretty!",
    "teacher": "A teacher explains: {caption} This landscape shows how geography influences climate and human settlement.",
    "poet": "A poet muses: {caption} The river whispers secrets to the mountains, painting dreams upon the sky.",
    "woman": "From a woman's perspective: {caption} The gentle flow of the river reminds me of resilience and grace.",
    "man": "From a man's perspective: {caption} The vastness of the mountains inspires strength and adventure.",
    "general": "General caption: {caption} A breathtaking view of nature's harmony between land, water, and sky."
}


# Helper function to stylize caption using GPT-2

def stylize_caption(base_caption, observer):
    prompts = {
        "historian": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Historian – describe it with historical depth and context.",
        "philosopher": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Philosopher – reflect on its meaning and existential perspective.",
        "poet": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Poet – express it with metaphors and emotions.",
        "baby": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Baby – use simple words and naive curiosity.",
        "teacher": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Teacher – use an explanatory and instructive tone.",
        "woman": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Woman – use an empathetic, emotionally rich perspective.",
        "man": f"You are given an image caption: {base_caption}. Rewrite this caption in the voice and style of a Man – use a straightforward, confident tone.",
        "general": f"You are given an image caption: {base_caption}. Rewrite this caption in a neutral style."
    }
    prompt = prompts.get(observer, str(base_caption))
    # Longer output for historian, philosopher, poet
    if observer in ["historian", "philosopher", "poet"]:
        result = text_gen(prompt, max_length=60, min_length=20, num_return_sequences=1, do_sample=True)
        text = result[0]['generated_text'].strip()
        # Show the prompt in the output for debugging/analysis
        return text
    else:
        result = text_gen(prompt, max_length=20, min_length=8, num_return_sequences=1, do_sample=True)
        text = result[0]['generated_text']
        # Show the prompt in the output for debugging/analysis
        if '.' in text:
            short_caption = text.split('.', 1)[0].strip() + '.'
        else:
            short_caption = text.strip()
        return short_caption


@app.route('/caption', methods=['POST'])
def caption():
    file = request.files['image']
    model_name = request.form.get('model', 'blip')
    observer = request.form.get('observer', None)
    image = Image.open(io.BytesIO(file.read()))
    model_info = MODELS.get(model_name)
    if not model_info:
        return jsonify({"error": "Model not found."}), 400
    processor = model_info["processor"]
    model = model_info["model"]
    inputs = processor(image, return_tensors="pt")
    out = model.generate(**inputs)
    base_caption = processor.decode(out[0], skip_special_tokens=True)
    if observer and observer != "general":
        stylized_caption = stylize_caption(base_caption, observer)
        return jsonify({"caption": stylized_caption, "base_caption": base_caption, "model": model_name, "observer": observer})
    else:
        return jsonify({"caption": base_caption, "base_caption": base_caption, "model": model_name, "observer": observer})

@app.route('/models', methods=['GET'])
def models():
    return jsonify({"models": list(MODELS.keys())})

@app.route('/observers', methods=['GET'])
def observers():
    return jsonify({"observers": list(observer_templates.keys())})

if __name__ == '__main__':
    app.run(debug=False)
