import pika
import json
import time
from generate_orders import generate_order

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

TOTAL_MESSAGES = 1000

start = time.time()

for i in range(TOTAL_MESSAGES):

    order = generate_order(1)

    # FORCE ONE FAILED MESSAGE
    if i == 10:
        order['force_fail'] = True
    else:
        order['force_fail'] = False

    channel.basic_publish(
        exchange='order-exchange',
        routing_key='',
        body=json.dumps(order)
    )

    print(
        f"RabbitMQ Produced: "
        f"{order['order_id']}"
    )

end = time.time()

print(f"\nProduced {TOTAL_MESSAGES} messages")
print(f"Total Time: {end-start:.2f} sec")

print(
    f"Throughput: "
    f"{TOTAL_MESSAGES/(end-start):.2f} msg/sec"
)

connection.close()