import random

sequence = []
for i in range(100):
    # sequence.append(random.randint(1, 100))
    sequence.append(int(100 * 1.047 ** i))
sequence.sort()

with open("clipboard.txt", "w") as f:
    for i in sequence:
        f.write(str(i) + "\n")