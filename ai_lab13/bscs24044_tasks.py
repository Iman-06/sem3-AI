import os
import cv2
import numpy as np
from random import shuffle

def load_dataset(dataset_path, img_size=(50, 50)):
    data = []
    labels = []

    for folder in os.listdir(dataset_path):
        folder_path = os.path.join(dataset_path, folder)

        if not os.path.isdir(folder_path):
            continue

        label = folder  

        for img_name in os.listdir(folder_path):
            img_path = os.path.join(folder_path, img_name)

            img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
            if img is None:
                continue

            img = cv2.resize(img, img_size)

            img = img.astype("float32") / 255.0 # pixels are now from 0 to 1 instead of 0 to 255

            img = img.flatten()

            data.append(img)
            labels.append(label)

    data = np.array(data)
    labels = np.array(labels)

    return data, labels

def train_test_split(data, labels, train_ratio=0.7):
    total = len(data)
    idx = list(range(total))
    shuffle(idx)

    split = int(total * train_ratio)

    train_idx = idx[:split]
    test_idx = idx[split:]

    return data[train_idx], data[test_idx], labels[train_idx], labels[test_idx]

def euclidean_distance(x1, x2):
    return np.sqrt(np.sum((x1 - x2) ** 2))

def cosine_similarity(x, y):
    dot = np.dot(x, y)
    norm_x = np.linalg.norm(x)
    norm_y = np.linalg.norm(y)

    if norm_x == 0 or norm_y == 0:
        return -1 
    return dot / (norm_x * norm_y)
def knn_predict(X_train, y_train, x_test, K, distance_type="euclidean"):
    scores = []

    for i in range(len(X_train)):

        if distance_type == "euclidean":
            d = euclidean_distance(X_train[i], x_test)
            scores.append((d, y_train[i]))

        elif distance_type == "cosine":
            s = cosine_similarity(X_train[i], x_test)
            scores.append((s, y_train[i]))
    if distance_type == "euclidean":
        scores.sort(key=lambda x: x[0])           

    elif distance_type == "cosine":
        scores.sort(key=lambda x: x[0], reverse=True) 

    neighbors = scores[:K]
    labels = [label for _, label in neighbors]

    return max(set(labels), key=labels.count)

def evaluate(X_train, y_train, X_test, y_test, K, distance_type):
    correct = 0

    for i in range(len(X_test)):
        pred = knn_predict(X_train, y_train, X_test[i], K, distance_type)
        if pred == y_test[i]:
            correct += 1

    return (correct / len(X_test)) * 100

dataset_path = "dataset/"
#IMG_SIZE = (50, 50)
IMG_SIZE = (100, 100)
data, labels = load_dataset(dataset_path, IMG_SIZE)

X_train, X_test, y_train, y_test = train_test_split(data, labels)

for K in [3, 5, 7, 9]:
    print(f"\nK = {K}")

    acc_e = evaluate(X_train, y_train, X_test, y_test, K, "euclidean")
    print("Euclidean Accuracy:", acc_e)

    acc_c = evaluate(X_train, y_train, X_test, y_test, K, "cosine")
    print("Cosine Accuracy:", acc_c)
