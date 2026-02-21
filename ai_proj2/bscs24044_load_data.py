import os
import numpy as np
import cv2  
def load_images(dataset_path):
    dataset = []
    for filename in os.listdir(dataset_path):
        if filename.endswith(".jpg"):
            image_path = os.path.join(dataset_path, filename)
            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            image_vector = image.flatten()
            name = filename.replace(".jpg", "")
            subject, expression = name.split("_")
            dataset.append({
                "subject": subject,
                "expression": expression,
                "image": image_vector
            })
    return dataset
