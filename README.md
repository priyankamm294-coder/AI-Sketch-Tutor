# 🎨 AI Sketch Tutor

## Project Overview

AI Sketch Tutor is a Python-based application that helps users learn sketching from images. Unlike traditional image-to-sketch converters, this project aims to teach users how to draw by providing sketch generation and drawing guidance. The application is built using Streamlit for the user interface and OpenCV for image processing.

---

## Features

- Upload an image
- Display the original image
- Convert the image to grayscale
- Apply Gaussian blur
- Detect image edges
- Generate a pencil sketch
- Display sketch learning guidance
- Provide drawing tips
- Download the generated pencil sketch

---

## Technologies Used

- Python
- Streamlit
- OpenCV
- NumPy
- Pillow (PIL)

---

## Project Workflow

```
Upload Image
      │
      ▼
Original Image
      │
      ▼
Grayscale Conversion
      │
      ▼
Gaussian Blur
      │
      ▼
Edge Detection
      │
      ▼
Pencil Sketch Generation
      │
      ▼
Sketch Learning Guide
      │
      ▼
Download Pencil Sketch
```

---

## Folder Structure

```
AI-Sketch-Tutor/
│
├── app.py
├── README.md
├── requirements.txt
├── output/
├── demo/
├── images/
└── .gitignore
```

---

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project folder

```bash
cd AI-Sketch-Tutor
```

3. Install the required libraries

```bash
pip install -r requirements.txt
```

4. Run the application

```bash
streamlit run app.py
```

---

## Current Progress

- ✅ Phase 1 – Image Upload
- ✅ Phase 2 – Image Processing (Grayscale, Blur, Edge Detection)
- ✅ Phase 3 – Pencil Sketch Generation
- ✅ Phase 4 – Sketch Learning Guide
- ✅ Phase 5 – User Interface Improvements

---

## Future Enhancements

- AI object detection
- Dynamic step-by-step drawing instructions
- Paper layout and margin guidance
- AI feedback on user sketches
- Difficulty levels (Beginner, Intermediate, Advanced)
- Progress tracking for learners

---

## Author

**Priyanka**

Computer Science Engineering Student

---

## License

This project is created for educational and learning purposes.