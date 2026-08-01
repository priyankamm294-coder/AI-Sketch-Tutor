import streamlit as st
from PIL import Image

# Page title
st.set_page_config(page_title="AI Sketch Tutor")

st.title("🎨 AI Sketch Tutor")

st.write("Upload an image to begin learning sketching.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Original Image",
        use_container_width=True
    )