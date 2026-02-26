from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def run_kmeans(X, n_clusters=4):
    """
    Run KMeans clustering.
    """
    model = KMeans(n_clusters=n_clusters, random_state=42)
    labels = model.fit_predict(X)
    return model, labels


def compute_silhouette(X, labels):
    """
    Compute silhouette score.
    """
    return silhouette_score(X, labels)