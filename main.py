import numpy as np

class Node:

    def __init__(self, weights: np.ndarray, biases: np.ndarray) -> None:

        self.weights = weights
        self.biases = biases
