from kafka import KafkaProducer
import json
import time
from generate_orders import generate_order

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

TOTAL_MESSAGES = 1000

start = time.time()

for i in range(TOTAL_MESSAGES):

    order = generate_order(i)

    producer.send(
        'orders',
        value=order
    )

    print(f"Kafka Produced: {order['order_id']}")

producer.flush()

end = time.time()

print(f"\nProduced {TOTAL_MESSAGES} messages")
print(f"Time: {end-start:.2f} sec")
print(
    f"Throughput: "
    f"{TOTAL_MESSAGES/(end-start):.2f} msg/sec"
)

producer.close()