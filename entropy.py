import math
import os

def calculate_entropy(data):
    probabilities = [float(data.count(c)) / len(data) for c in set(data)]
    entropy = - sum(p * math.log(p) / math.log(2.0) for p in probabilities)
    return entropy

files = os.listdir(".")
for file in files:
    if file.endswith(".sub"):
        with open(file, "r") as f:
            for line in f:
                new_line = line.strip("\n")
                if "Data_RAW" in new_line:
                    bin_raw = new_line.split("Data_RAW: ")[1].strip()
                    entropy = calculate_entropy(bin_raw)
                    if entropy > 2:
                        print(f"{file}: {entropy} | likely")

                    else:
                        print(f"{file}: {entropy} | unlikely")