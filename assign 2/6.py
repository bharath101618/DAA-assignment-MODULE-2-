# Function to generate combinations (same as you wrote)
def combination(lst, r):
    if r == 0:
        return [[]]
    if r > len(lst):
        return []
    if len(lst) == 0:
        return []

    result = []

    first = lst[0]
    remaining = lst[1:]

    # Include the first item
    infirst = combination(remaining, r - 1)
    for c in infirst:
        result.append([first] + c)

    # Exclude the first item
    exfirst = combination(remaining, r)
    for c in exfirst:
        result.append(c)

    return result


# Step 1: Define the values and weights of items
values = [20, 5, 10, 40, 15, 25]
weights = [1, 2, 3, 8, 7, 4]
capacity = 10
n = len(values)

max_value = 0
best_items = []

# Step 2: Try all combinations (from 1 to n items)
for r in range(1, n + 1):
    combos = combination(list(range(n)), r)
    for combo in combos:
        total_value = 0
        total_weight = 0

        # Calculate total weight and value for this combination
        for i in combo:
            total_value += values[i]
            total_weight += weights[i]

        # Step 3: Check if it's the best so far
        if total_weight <= capacity and total_value > max_value:
            max_value = total_value
            best_items = combo

# Step 4: Print result
print("Best combination of items (index numbers):", best_items)
print("Maximum value:", max_value)
