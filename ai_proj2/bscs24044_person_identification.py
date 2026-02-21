import numpy as np
from bscs24044_pca_utils import standardize, compute_pca, reconstruct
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
