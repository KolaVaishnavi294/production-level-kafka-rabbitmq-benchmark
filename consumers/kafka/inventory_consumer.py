import json
import time
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'orders',
    bootstrap_servers='127.0.0.1:9092',
    auto_offset_reset='earliest',
    enable_auto_commit=False,
    group_id='inventory-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

count = 0

latencies = []

start = time.time()

for message in consumer:

    data = message.value

    received_ns = time.time_ns()

    latency_ms = (
        received_ns - data['produced_at_ns']
    ) / 1_000_000

    latencies.append(latency_ms)

    print(
        f"Inventory Consumed: {data['order_id']} "
        f"Latency={latency_ms:.2f} ms"
    )

    consumer.commit()

    count += 1

    if count >= 1000:
        break

end = time.time()

print("\nInventory Consumer Completed")
print(f"Messages: {count}")
print(f"Total Time: {end-start:.2f} sec")
print(f"Avg Latency: {sum(latencies)/len(latencies):.2f} ms")