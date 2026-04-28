# 🌿 Plant Disease Classification App

A Computer Vision web application for classifying plant leaf images into three categories:

- ✅ Healthy
- 🍄 Powdery Mildew
- 🟤 Rust Disease

The app is deployed on Hugging Face Spaces using Gradio.

🔗 **Live Demo:**  
https://huggingface.co/spaces/amr552/Plant_disease_clasification

---

## 📌 Project Overview

This project focuses on plant disease recognition using deep learning and image classification.

The goal is to classify plant leaf images based on visible disease symptoms. The model predicts whether a plant leaf is healthy, affected by powdery mildew, or affected by rust disease.

This project demonstrates the full Computer Vision workflow:

- Dataset preparation
- Image preprocessing
- Deep learning model training
- Model saving
- Gradio app development
- Hugging Face Spaces deployment
- GitHub portfolio documentation

---

## 🧠 Why This Project Matters

Plant diseases can seriously affect crop productivity, quality, and agricultural sustainability.

Early detection is important because:

- 🌱 It helps farmers respond faster
- 📉 It can reduce crop loss
- 🔬 It supports plant health monitoring
- 🤖 It shows how AI can assist agriculture
- 📷 It makes disease recognition easier through image-based diagnosis

Computer Vision can be used as a decision-support tool for farmers, researchers, and agricultural specialists.

---

## 🗂️ Dataset Description

The project uses the **Plant Disease Recognition Dataset**.

The dataset contains **1,530 images** divided into:

- Training set
- Validation set
- Test set

### Classes

| Class | Description |
|---|---|
| Healthy | Leaf image without visible disease symptoms |
| Powdery | Leaf affected by powdery mildew |
| Rust | Leaf affected by rust disease |

---

## 🍄 Disease Classes

### 1. Healthy

Healthy leaves show normal plant appearance without clear symptoms of fungal infection, discoloration, or disease marks.

---

### 2. Powdery Mildew

Powdery mildew is a fungal disease that affects many types of plants.

Common symptoms include:

- White powdery spots on leaves and stems
- Disease spread on above-ground plant parts
- Higher risk in humid and moderate-temperature environments
- Possible reduction in crop yield if not controlled

---

### 3. Rust Disease

Rust diseases are caused by pathogenic fungi.

Common symptoms include:

- Brown, orange, or rust-colored spots
- Powder-like fungal deposits on plant surfaces
- Yellowing or weakening of affected leaves
- Possible plant growth reduction in severe infections

---

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- NumPy
- Pillow
- Gradio
- Hugging Face Spaces
- Git / GitHub

---

## 🚀 Deployment

The application is deployed using **Hugging Face Spaces** with **Gradio**.

Live app:

```text
https://huggingface.co/spaces/amr552/Plant_disease_clasification
