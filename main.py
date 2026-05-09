test_dict = {'a': 1, 'b': 2, 'c': 1, 'd': 3, 'e': 2, 'f': 1}
value = 1
counts = {}
for v in test_dict.values():
    counts[v] = counts.get(v, 0) + 1
print(counts.get(value, 0))
