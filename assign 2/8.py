# Get size of first matrix
r1 = int(input("Enter rows for Matrix A: "))
c1 = int(input("Enter columns for Matrix A: "))

# Get size of second matrix
r2 = int(input("Enter rows for Matrix B: "))
c2 = int(input("Enter columns for Matrix B: "))

# Check if multiplication is possible
if c1 != r2:
    print("Multiplication not possible!")
    exit()

# Get Matrix A
print("\nEnter elements of Matrix A:")
A = []
for i in range(r1):
    row = []
    for j in range(c1):
        val = int(input(f"A[{i}][{j}]: "))
        row.append(val)
    A.append(row)

# Get Matrix B
print("\nEnter elements of Matrix B:")
B = []
for i in range(r2):
    row = []
    for j in range(c2):
        val = int(input(f"B[{i}][{j}]: "))
        row.append(val)
    B.append(row)

# Create result matrix with zeros
result = []
for i in range(r1):
    row = []
    for j in range(c2):
        row.append(0)
    result.append(row)

# Multiply A and B
for i in range(r1):
    for j in range(c2):
        for k in range(c1):
            result[i][j] = result[i][j] + (A[i][k] * B[k][j])

# Print result
print("\nResultant Matrix:")
for i in range(r1):
    print(result[i])
