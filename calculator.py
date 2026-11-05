def sqrt_value(x):
    if x < 0:
        raise ValueError("Square root is not defined for negative numbers.")

    return x ** 0.5