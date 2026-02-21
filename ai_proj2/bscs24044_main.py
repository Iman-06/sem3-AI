import random
from collections import defaultdict
from bscs24044_load_data import load_images
from bscs24044_person_identification import train_person, identify_person
from bscs24044_expression_recognition import train_expression, classify_expression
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
