def sort_by_key_manual(data, key):
    # Using a simple Bubble Sort for demonstration
    items = data[:]  # shallow copy
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items[j][key] > items[j + 1][key]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items
def sort_by_key_manual(data, key):
    # Using a simple Bubble Sort for demonstration
    items = data[:]  # shallow copy
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items[j][key] > items[j + 1][key]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items
