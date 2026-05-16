import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)

channel = connection.channel()

# ------------------------
# MAIN EXCHANGE
# ------------------------

channel.exchange_declare(
    exchange='order-exchange',
    exchange_type='fanout',
    durable=True
)

# ------------------------
# DEAD LETTER EXCHANGE
# ------------------------

channel.exchange_declare(
    exchange='dlx-exchange',
    exchange_type='direct',
    durable=True
)

# ------------------------
# FAILED QUEUE
# ------------------------

channel.queue_declare(
    queue='failed-orders-q',
    durable=True
)

channel.queue_bind(
    exchange='dlx-exchange',
    queue='failed-orders-q',
    routing_key='failed'
)

# ------------------------
# COMMON DLX SETTINGS
# ------------------------

args = {
    'x-dead-letter-exchange': 'dlx-exchange',
    'x-dead-letter-routing-key': 'failed'
}

# ------------------------
# INVENTORY QUEUE
# ------------------------

channel.queue_declare(
    queue='inventory-q',
    durable=True,
    arguments=args
)

channel.queue_bind(
    exchange='order-exchange',
    queue='inventory-q'
)

# ------------------------
# NOTIFICATION QUEUE
# ------------------------

channel.queue_declare(
    queue='notification-q',
    durable=True,
    arguments=args
)

channel.queue_bind(
    exchange='order-exchange',
    queue='notification-q'
)

# ------------------------
# ANALYTICS QUEUE
# ------------------------

channel.queue_declare(
    queue='analytics-q',
    durable=True,
    arguments=args
)

channel.queue_bind(
    exchange='order-exchange',
    queue='analytics-q'
)

print("RabbitMQ setup complete with DLX")

connection.close()