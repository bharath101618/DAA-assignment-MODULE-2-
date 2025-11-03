

# Step 1: Define item values and weights
values = [20, 5, 10, 40, 15, 25]
weights = [1, 2, 3, 8, 7, 4]
capacity = 10  # Maximum weight the sack can carry
n = len(values)

max_value = 0
best_items = []

# Step 2: Loop through all possible combinations (2^n)
for i in range(2 ** n):  # 0 to 63 for 6 items
    total_value = 0
    total_weight = 0
    selected_items = []

    # Step 3: Check each bit (whether the item is taken or not)
    num = i
    for j in range(n):
        bit = num % 2  # get last bit (0 or 1)
        num = num // 2  # remove last bit

        if bit == 1:
            total_value += values[j]
            total_weight += weights[j]
            selected_items.append(1)
        else:
            selected_items.append(0)

    # Step 4: If within capacity and has higher value, update best
    if total_weight <= capacity and total_value > max_value:
        max_value = total_value
        best_items = selected_items

# Step 5: Print results
print("Best Combination (1 = included, 0 = not included):", best_items)
print("Maximum Value:", max_value)
