import pandas as pd
import numpy as np

np.random.seed(42)

data = []

for _ in range(1000):
    cpu = np.random.randint(0, 100)
    ram = np.random.randint(0, 100)
    disk = np.random.randint(0, 100)

    if cpu > 85 or ram > 85 or disk > 90:
        label = 2
    elif cpu > 60 or ram > 60:
        label = 1
    else:
        label = 0

    data.append([cpu, ram, disk, label])

df = pd.DataFrame(data, columns=["cpu", "ram", "disk", "status"])
df.to_csv("system_data.csv", index=False)

print("Data created")