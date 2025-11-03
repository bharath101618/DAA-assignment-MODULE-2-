num = int(input("Enter an integer: "))
# Step 1: find binary equivalent
binary = [] #this will store the binary value
n = num #copu the input value without affecting the original value

if n == 0: # If the number is 0, its binary form is simply 0
    binary.append(0)
else:
     # Keep dividing the number by 2 until it becomes 0
    while n > 0:
        rem = n % 2          # remainder will be 0 or 1
        binary.append(rem)   # store remainder
        n = n // 2           # divide number by 2

reversed_binary = []
i = len(binary) - 1
while i >= 0:
    reversed_binary.append(binary[i])
    i = i - 1

print("Binary equivalent of", num, "is:", reversed_binary)

pos = int(input("Enter the bit position to check (0 for rightmost): "))


# Convert bit position (from right) into correct list index (from left)
index = len(reversed_binary) - 1 - pos

if index < 0 or index >= len(reversed_binary):
    print("Invalid position!")
else:
    bit = reversed_binary[index]
    if bit == 1:
        print("True (bit is 1)")
    else:
        print("False (bit is 0)")
