import numpy as np

sales = np.array([
    [120, 75, 180, 95, 140],
    [60, 110, 90, 170, 130],
    [200, 155, 80, 65, 190],
    [95, 125, 145, 105, 70],
], dtype=float)
original = sales.copy()

shop_ids = np.flatnonzero(np.any(sales < 80, axis=1))

subset = sales[np.ix_(shop_ids, [4, 1, 3])].copy()

subset[subset < 90] = 90

bonuses = np.array([10, 0, 5])
factors = np.array([0.9, 1.0, 0.8])
result = np.clip((subset + bonuses) * factors, 0, 200)

means = result.mean(axis=1)
best_shop_id = int(shop_ids[np.argmax(means)])

centered = result - result.mean(axis=1, keepdims=True)

print("Selected shop indices:", shop_ids)
print("Adjusted subset:\n", subset)
print("Final matrix:\n", result)
print("Means:", means)
print("Best shop:", best_shop_id)
print("Deviations:\n", centered)

assert shop_ids.tolist() == [0, 1, 2, 3]
assert subset.tolist() == [[140, 90, 95], [130, 110, 170],
                           [190, 155, 90], [90, 125, 105]]
assert np.allclose(result, [[135, 90, 80], [126, 110, 140],
                            [180, 155, 76], [90, 125, 88]])
assert best_shop_id == 2
assert np.allclose(centered.mean(axis=1), 0)
assert np.array_equal(sales, original)
assert not np.shares_memory(subset, sales)