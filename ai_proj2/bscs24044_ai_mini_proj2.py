import numpy as np
import os
import cv2
import random
from collections import defaultdict
def standardize(X):
    mean = np.mean(X, axis=0) #we r computing mean for each pixel 
    std = np.std(X, axis=0) + 1e-8 # 1e-8 to avoid division by zero
    X_std = (X - mean) / std
    return X_std, mean, std

def compute_pca(X, variance_threshold=0.99):
    N, D = X.shape  # N = num_images, D = num_pixels
    X_centered = X - np.mean(X, axis=0)
    if D > N:  
        cov_small = np.dot(X_centered, X_centered.T) / (N - 1)  # to make smaller
        eigvals_small, eigvecs_small = np.linalg.eigh(cov_small) 
        eigvecs = np.dot(X_centered.T, eigvecs_small) # map it back to origninal space
        eigvecs = eigvecs / np.linalg.norm(eigvecs, axis=0) 
        eigvals = eigvals_small * (N - 1) / (N - 1) 
    else:
        cov = np.cov(X, rowvar=False) # compute covar matrix on basis of pixels 
        eigvals, eigvecs = np.linalg.eigh(cov)
    sorted_indices = np.argsort(eigvals)[::-1]  #pca needs largest variance first
    eigvals = eigvals[sorted_indices]
    eigvecs = eigvecs[:, sorted_indices]
    total_var = np.sum(eigvals)
    current_var = 0
    k = 0
    for val in eigvals:
        current_var += val
        k += 1
        if current_var / total_var >= variance_threshold:
            break

    return eigvecs[:, :k], eigvals[:k]
   
def reconstruct(X, mean, eigvecs):
    X_centered = X - mean
    coefficients = np.dot(X_centered, eigvecs)
    reconstructed = np.dot(coefficients, eigvecs.T) + mean
    return reconstructed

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

def train_person(images):
    X = np.array(images)
    X_std, mean, std = standardize(X)
    eigvecs, _ = compute_pca(X_std)
    return mean, std, eigvecs

def identify_person(test_image, models):
    errors = []
    for mean, std, eigvecs in models:
        test_std = (test_image - mean) / std #test image should also be standardized
        recon = reconstruct(test_std, np.zeros_like(mean), eigvecs) # we already computed mean subtraction so use zero
        error = np.linalg.norm(test_std - recon) #euclidean error
        errors.append(error)
    return np.argmin(errors)

def train_expression(images):
    X = np.array(images)
    X_std, mean, std = standardize(X)
    eigvecs, _ = compute_pca(X_std)
    return mean, std, eigvecs

def classify_expression(test_image, models):
    errors = []
    for mean, std, eigvecs in models:
        test_std = (test_image - mean) / std
        recon = reconstruct(test_std, np.zeros_like(mean), eigvecs)
        error = np.linalg.norm(test_std - recon)
        errors.append(error)
    return np.argmin(errors)

DATASET_PATH = "dataset"
data = load_images(DATASET_PATH)
persons = defaultdict(list)
for item in data:
    persons[item["subject"]].append(item["image"])
person_models = []
subjects = list(persons.keys())
test_images = {}
for subject in subjects:
    random.shuffle(persons[subject])
    train_imgs = persons[subject][:10]
    test_images[subject] = persons[subject][10]
    person_models.append(train_person(train_imgs))
correct = 0
for i, subject in enumerate(subjects):
    pred = identify_person(test_images[subject], person_models)
    if pred == i:
        correct += 1
print("Person Identification Accuracy:", correct / len(subjects))

VALID_EXPRESSIONS = ["happy", "normal", "sad", "sleepy", "surprised", "wink"]

random.shuffle(subjects)
train_subjects = subjects[:10]
test_subjects = subjects[10:]
expr_train = defaultdict(list)
expr_test = []
for item in data:
    if item["expression"] not in VALID_EXPRESSIONS:
        continue
    if item["subject"] in train_subjects:
        expr_train[item["expression"]].append(item["image"])
    else:
        expr_test.append(item)
expr_models = []
expr_labels = []
for expr in VALID_EXPRESSIONS:
    if len(expr_train[expr]) > 0:
        expr_models.append(train_expression(expr_train[expr]))
        expr_labels.append(expr)
correct = 0
for item in expr_test:
    pred = classify_expression(item["image"], expr_models)
    if expr_labels[pred] == item["expression"]:
        correct += 1
print("Expression Recognition Accuracy:", correct / len(expr_test))
