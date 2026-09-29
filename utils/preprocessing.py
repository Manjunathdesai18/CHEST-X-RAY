import cv2
import numpy as np
from PIL import Image

def apply_clahe(image_path, output_path):
    """
    Applies Contrast Limited Adaptive Histogram Equalization (CLAHE)
    to a chest X-ray image to enhance details.
    """
    # Read image in Greyscale
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise ValueError(f"Could not read image at {image_path}")

    # Apply CLAHE
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    clahe_img = clahe.apply(img)

    # Save processed image
    cv2.imwrite(output_path, clahe_img)
    return True
