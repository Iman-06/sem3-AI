import pandas as pd
import numpy as np
from sklearn.metrics import confusion_matrix

df_train = pd.read_csv("train.csv")
df_test = pd.read_csv("test.csv")

print("Training data shape:", df_train.shape)
print("Testing data shape:", df_test.shape)

print("\nClass distribution:")
class_counts = df_train['label'].value_counts()
for label, count in class_counts.items():
    print(f"  {label}: {count}")

df_train = df_train.dropna()
df_test = df_test.dropna()

def clean_text(text):
    if not isinstance(text, str):
        return []
    return text.lower().strip().split()

vocabulary = set()
for message in df_train['Message']:
    tokens = clean_text(message)
    vocabulary.update(tokens)

vocab_list = sorted(vocabulary)
vocab_size = len(vocab_list)
word_index_map = {word: idx for idx, word in enumerate(vocab_list)}

print(f"\nVocabulary size: {vocab_size}")

def text_to_counts(text):
    count_vec = np.zeros(vocab_size, dtype=int)
    tokens = clean_text(text)
    for token in tokens:
        if token in word_index_map:
            count_vec[word_index_map[token]] += 1
    return count_vec

train_features = np.array([text_to_counts(msg) for msg in df_train['Message']])
test_features = np.array([text_to_counts(msg) for msg in df_test['Message']])

train_labels = df_train['label'].values
test_labels = df_test['label'].values

unique_classes = np.unique(train_labels)
prior_probs = {}

print("\nPrior Probabilities:")
for cls in unique_classes:
    class_count = np.sum(train_labels == cls)
    prior_probs[cls] = class_count / len(train_labels)
    print(f"  P({cls}) = {prior_probs[cls]:.4f}")

likelihood = {}

for cls in unique_classes:
    class_mask = (train_labels == cls)
    class_word_counts = np.sum(train_features[class_mask], axis=0)
    total_words_in_class = np.sum(class_word_counts)
    likelihood[cls] = class_word_counts / total_words_in_class

def classify_message(message):
    tokens = clean_text(message)
    scores = {}
    
    for cls in unique_classes:
        log_prob = np.log(prior_probs[cls])
        
        for token in tokens:
            if token in word_index_map:
                idx = word_index_map[token]
                word_prob = likelihood[cls][idx]
                
                if word_prob > 0:
                    log_prob += np.log(word_prob)
                else:
                    log_prob = -np.inf
                    break
        
        scores[cls] = log_prob
    
    if all(s == -np.inf for s in scores.values()):
        return unique_classes[0]
    
    return max(scores, key=scores.get)

predictions = np.array([classify_message(msg) for msg in df_test['Message']])

accuracy = np.mean(predictions == test_labels)
print(f"\nAccuracy: {accuracy:.4f}")

conf_matrix = confusion_matrix(test_labels, predictions)
print("\nConfusion Matrix:")
print(conf_matrix)

if len(unique_classes) == 2:
    tn, fp, fn, tp = conf_matrix.ravel()
    print(f"TN={tn}, FP={fp}, FN={fn}, TP={tp}")

print("\nTop Predictive Words:")
num_top = 10

for cls in unique_classes:
    top_indices = np.argsort(likelihood[cls])[::-1][:num_top]
    top_words = [vocab_list[idx] for idx in top_indices]
    print(f"  Class '{cls}': {', '.join(top_words)}")