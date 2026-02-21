import numpy as np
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
