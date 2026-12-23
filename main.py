import os
import sys

sys.set_int_max_str_digits(100000)
name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

total = 0
for token in data.split():
    # Parity from the last digit: only even tokens need big-int parsing.
    if token[-1] in b"02468" and token != b"0":
        x = int(token)
        total += x * x

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(total) + "\n")
