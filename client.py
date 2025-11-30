import requests
import math
import random
import time

URL = "http://127.0.0.1:8000/data"

def f(x):
    return abs(math.sin(x)) * math.exp(-math.cos(x))

xs = [i * 0.1 for i in range(300)]
values = [f(x) for x in xs]

for i in random.sample(range(len(values)), 5):
    values[i] += random.uniform(5, 10)

for v in values:
    requests.post(URL, json={"value": v})
    time.sleep(0.2)
