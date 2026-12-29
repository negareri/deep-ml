import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    """
    Randomly split a dataset into train, validation, and test subsets.
    """
    n = data.shape[0]

    if not (0 <= train_frac <= 1 and 0 <= validation_frac <= 1):
        raise ValueError("Fractions must be between 0 and 1")

    if train_frac + validation_frac > 1:
        raise ValueError("Sum of fractions cannot exceed 1")
    
    random_indices = np.random.default_rng(seed).permutation(n)

    train_end = int(n * train_frac)
    validation_end = train_end + int(n * validation_frac)

    shuffled = data[random_indices]

    train = shuffled[:train_end]
    validation = shuffled[train_end:validation_end]
    test = shuffled[validation_end:]

    return [train, validation, test]
