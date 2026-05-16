from faker import Faker
import uuid
import random
import time

fake = Faker()

def generate_order(payload_size_kb=1):

    payload = "X" * (payload_size_kb * 1024)

    return {
        "order_id": str(uuid.uuid4()),
        "customer_name": fake.name(),
        "product": fake.word(),
        "price": round(random.uniform(10, 1000), 2),
        "quantity": random.randint(1, 5),
        "timestamp": time.time(),
        "produced_at_ns": time.time_ns(),
        "payload": payload
    }