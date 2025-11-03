# Simple local simulation of brute-forcing a 4-digit OTP

import random
import time

# Create a random 4-digit OTP and keep it local
secret = random.randint(0, 9999)
secret_str = "{:04d}".format(secret)   # e.g. '0057'


start = time.time()
attempts = 0
found = None

# Try every code from 0000 to 9999
for n in range(10000):
    guess = "{:04d}".format(n)
    attempts += 1
    if guess == secret_str:
        found = guess
        break

end = time.time()

if found:
    print("Found OTP:", found)
    print("Attempts:", attempts)
    print("Time taken: {:.4f} seconds".format(end - start))
else:
    print("OTP not found.")
