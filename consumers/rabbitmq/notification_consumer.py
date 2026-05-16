import pika
import json
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

# Better throughput handling
channel.basic_qos(prefetch_count=100)

latencies = []
count = 0

def callback(ch, method, properties, body):

    global count

    data = json.loads(body)

    received_ns = time.time_ns()

    latency_ms = (
        received_ns - data['produced_at_ns']
    ) / 1_000_000

    latencies.append(latency_ms)

    try:

        # FORCE FAILURE FOR DLX TESTING
        if data.get('force_fail') is True:
            raise Exception("Forced failure for DLX")

        print(
            f"RabbitMQ Notification: "
            f"{data['order_id']} "
            f"Latency={latency_ms:.2f} ms"
        )

        # SUCCESS ACK
        ch.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except Exception as e:

        print(f"FAILED: {e}")

        # SEND TO DLX
        ch.basic_nack(
            delivery_tag=method.delivery_tag,
            requeue=False
        )

    count += 1

    if count >= 1000:

        print("\nRabbitMQ Notification Consumer Completed")
        print(f"Messages: {count}")

        print(
            f"Average Latency: "
            f"{sum(latencies)/len(latencies):.2f} ms"
        )

        print(
            f"Min Latency: "
            f"{min(latencies):.2f} ms"
        )

        print(
            f"Max Latency: "
            f"{max(latencies):.2f} ms"
        )

        ch.stop_consuming()

channel.basic_consume(
    queue='notification-q',
    on_message_callback=callback
)

print("Notification Consumer Waiting For Messages...")

channel.start_consuming()

connection.close()