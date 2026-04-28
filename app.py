import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image

# Load the best model saved during training
model = tf.keras.models.load_model('best_modelxception(3).h5')

# Define class names based on the dataset content and training labels
# The order is crucial and should match the model's output order
class_names = ['Healthy', 'Powdery', 'Rust']

# Image dimensions used during training
img_width, img_height = 224, 224

def predict_image(img):
    # Preprocess the input image
    img = img.resize((img_width, img_height))  # Resize to model's expected input size
    img_array = np.asarray(img)  # Convert PIL Image to NumPy array
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension (1, H, W, C)
    img_array = img_array / 255.0  # Normalize pixel values (0-255 to 0-1)

    # Make a prediction using the loaded model
    predictions = model.predict(img_array)[0]  # Get predictions for the single image

    # Map predictions to class names and probabilities
    confidences = {class_names[i]: float(predictions[i]) for i in range(len(class_names))}

    return confidences

# Create the Gradio interface
iface = gr.Interface(
    fn=predict_image,  # The prediction function
    inputs=gr.Image(type="pil", label="Upload Plant Leaf Image"),  # Input is an image, handled as a PIL object
    outputs=gr.Label(num_top_classes=3),  # Output displays top 3 predicted classes with probabilities
    title="Plant Disease Classification",  # Title for the Gradio app
    description="Upload an image of a plant leaf to classify if it's Healthy, Powdery, or Rust.",  # Description
    # Optionally, you can add example images for users to try out
    # examples=[
    #     ["path/to/healthy_example.jpg"],
    #     ["path/to/powdery_example.jpg"],
    #     ["path/to/rust_example.jpg"]
    # ]
)

# Launch the Gradio interface. Set share=True to generate a public link for Hugging Face Spaces.
# This link will be active for 24 hours.
iface.launch(share=True)