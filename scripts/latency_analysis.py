import numpy as np

latencies = [
    2.1,
    3.5,
    4.0,
    5.8,
    7.2,
    9.5,
    11.0
]

print("P50:", np.percentile(latencies, 50))
print("P95:", np.percentile(latencies, 95))
print("P99:", np.percentile(latencies, 99))