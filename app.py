import streamlit as st
import cv2
import numpy as np
from PIL import Image

# Page Configuration
st.set_page_config(page_title="AI Sketch Tutor")

# Title
st.title("🎨 AI Sketch Tutor")

st.write("Upload an image to begin learning sketching.")

# Upload Image
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Read image
    image = Image.open(uploaded_file)

    # Display Original Image
    st.image(
        image,
        caption="Original Image",
        use_container_width=True
    )

    # Convert to NumPy array
    image_array = np.array(image)

    # Convert to Grayscale
    gray = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    st.image(
        gray,
        caption="Grayscale Image",
        use_container_width=True
    )

    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(
        gray,
        (5,5),
        0
    )

    st.image(
        blur,
        caption="Blurred Image",
        use_container_width=True
    )

    # Detect Edges
    edges = cv2.Canny(
        blur,
        100,
        200
    )

    st.image(
        edges,
        caption="Outline Sketch",
        use_container_width=True
    )

    # Invert Grayscale Image
    inverted = 255 - gray

    st.image(
        inverted,
        caption="Inverted Image",
        use_container_width=True
    )

    # Blur the Inverted Image
    blurred_inverted = cv2.GaussianBlur(
        inverted,
        (21,21),
        0
    )

    st.image(
        blurred_inverted,
        caption="Blurred Inverted Image",
        use_container_width=True
    )

    # Invert Blurred Image
    inverted_blur = 255 - blurred_inverted

    st.image(
        inverted_blur,
        caption="Inverted Blurred Image",
        use_container_width=True
    )

    # Pencil Sketch
    sketch = cv2.divide(
        gray,
        inverted_blur,
        scale=256
    )

    st.image(
        sketch,
        caption="Pencil Sketch",
        use_container_width=True
    )