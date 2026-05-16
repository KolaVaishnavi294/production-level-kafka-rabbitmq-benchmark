from kafka import KafkaConsumer
import json
import time

consumer = KafkaConsumer(
    'orders',

    bootstrap_servers='localhost:9092',

    auto_offset_reset='earliest',

    enable_auto_commit=True,

    group_id='analytics-group',

    value_deserializer=lambda x:
        json.loads(x.decode('utf-8'))
)

latencies = []

count = 0

print("Analytics Consumer Waiting...")

for message in consumer:

    data = message.value

    received_ns = time.time_ns()

    latency_ms = (
        received_ns - data['produced_at_ns']
    ) / 1_000_000

    latencies.append(latency_ms)

    count += 1

    print(
        f"Analytics Consumed: "
        f"{data['order_id']} "
        f"Latency={latency_ms:.2f} ms"
    )

    if count >= 1000:

        print("\nAnalytics Consumer Completed")

       