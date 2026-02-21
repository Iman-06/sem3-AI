import numpy as np
from bscs24044_pca_utils import standardize, compute_pca, reconstruct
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
#same as person identification but for expressions