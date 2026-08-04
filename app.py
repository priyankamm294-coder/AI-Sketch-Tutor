import streamlit as st
import cv2
import numpy as np
from PIL import Image

# ----------------------------------------
# Page Configuration
# ----------------------------------------
st.set_page_config(
    page_title="AI Sketch Tutor",
    layout="wide"
)

# ----------------------------------------
# Sidebar
# ----------------------------------------
st.sidebar.title("🎨 AI Sketch Tutor")

st.sidebar.markdown("""
## Features

✅ Upload Image

✅ Grayscale Conversion

✅ Gaussian Blur

✅ Edge Detection

✅ Pencil Sketch

✅ AI Sketch Guide

✅ Download Sketch
""")

st.sidebar.info("""
Future Features

• AI Object Detection

• Step-by-Step Drawing

• AI Sketch Feedback

• Difficulty Levels
""")

# ----------------------------------------
# Main Title
# ----------------------------------------
st.title("🎨 AI Sketch Tutor")

st.write("Upload an image and learn sketching step by step.")

# ----------------------------------------
# Upload Image
# ----------------------------------------
uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

# ----------------------------------------
# Process Image
# ----------------------------------------
if uploaded_file is not None:

    # Read Image
    image = Image.open(uploaded_file)

    # Display Original
    st.header("Original Image")

    st.image(
        image,
        use_container_width=True
    )

    # Convert to NumPy
    image_array = np.array(image)

    # Grayscale
    gray = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    st.header("Grayscale Image")

    st.image(
        gray,
        use_container_width=True
    )

    # Blur
    blur = cv2.GaussianBlur(
        gray,
        (5,5),
        0
    )

    st.header("Blurred Image")

    st.image(
        blur,
        use_container_width=True
    )

    # Edge Detection
    edges = cv2.Canny(
        blur,
        100,
        200
    )

    st.header("Outline Sketch")

    st.image(
        edges,
        use_container_width=True
    )

    # Invert Image
    inverted = 255 - gray

    st.header("Inverted Image")

    st.image(
        inverted,
        use_container_width=True
    )

    # Blur Inverted
    blurred_inverted = cv2.GaussianBlur(
        inverted,
        (21,21),
        0
    )

    st.header("Blurred Inverted Image")

    st.image(
        blurred_inverted,
        use_container_width=True
    )

    # Invert Again
    inverted_blur = 255 - blurred_inverted

    st.header("Inverted Blurred Image")

    st.image(
        inverted_blur,
        use_container_width=True
    )

    # Pencil Sketch
    sketch = cv2.divide(
        gray,
        inverted_blur,
        scale=256
    )

    st.header("✏ Pencil Sketch")

    st.image(
        sketch,
        use_container_width=True
    )

    # ----------------------------------------
    # Phase 4
    # ----------------------------------------

    st.divider()

    st.header("📖 AI Sketch Learning Guide")

    st.markdown("""
### Step 1
Start sketching from the **center of the page**.

### Step 2
Draw the **largest basic shape** first.

Examples:

• Circle

• Oval

• Rectangle

### Step 3
Complete the outer outline.

### Step 4
Draw medium-sized parts.

### Step 5
Add small details.

### Step 6
Erase unnecessary guide lines.

### Step 7
Add shading.
""")

    st.header("💡 Sketch Tips")

    st.success("""
✔ Draw lightly.

✔ Keep equal margins.

✔ Draw big shapes first.

✔ Don't press the pencil hard.

✔ Compare with the reference image.

✔ Shade only after completing the outline.

✔ Practice regularly.
""")

    # ----------------------------------------
    # Phase 5
    # ----------------------------------------

    st.divider()

    st.header("📥 Download Sketch")

    sketch_bytes = cv2.imencode(
        ".png",
        sketch
    )[1].tobytes()

    st.download_button(
        label="Download Pencil Sketch",
        data=sketch_bytes,
        file_name="pencil_sketch.png",
        mime="image/png"
    )

    st.divider()

    st.header("📊 Project Summary")

    st.write("""
This application performs:

1. Image Upload

2. Grayscale Conversion

3. Gaussian Blur

4. Edge Detection

5. Pencil Sketch Generation

6. AI Sketch Learning Guide

7. Sketch Tips

8. Download Pencil Sketch
""")

    st.divider()

    st.caption(
        "AI Sketch Tutor | Developed using Python, OpenCV and Streamlit"
    )