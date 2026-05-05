import random

for size in [100, 300, 500, 1000, 1500, 2000]:
    data = random.sample(range(0, 100000), size)

    data.sort(reverse=False)

    with open(f"data_{size}.txt", "w") as f:
        f.write(" ".join(map(str, data)))