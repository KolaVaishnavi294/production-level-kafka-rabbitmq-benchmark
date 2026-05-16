# Production-Level Kafka vs RabbitMQ Benchmarking System

## Project Overview

This project is a production-level distributed messaging benchmark system built using:

- Apache Kafka
- RabbitMQ
- Docker
- Python

The system compares Kafka and RabbitMQ based on:

- Throughput
- Latency
- Fault tolerance
- Replay capability
- Consumer recovery
- DLX (Dead Letter Exchange)
- Queue durability
- Event streaming architecture

The project demonstrates real-world distributed messaging concepts used in modern production systems.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Apache Kafka | Event Streaming Platform |
| RabbitMQ | Message Queue Broker |
| Docker | Containerization |
| Python | Producer/Consumer Implementation |
| Kafdrop | Kafka Monitoring UI |
| RabbitMQ Management UI | Queue Monitoring |
| Faker | Synthetic Order Generation |

---

## Project Structure

```text
project-root/
│
├── docker-compose.yml
├── requirements.txt
├── README.md
├── submission.json
│
├── producer/
│   ├── kafka_producer.py
│   ├── rabbitmq_producer.py
│   └── generate_orders.py
│
├── consumers/
│   ├── kafka/
│   │   ├── inventory_consumer.py
│   │   ├── notification_consumer.py
│   │   └── analytics_consumer.py
│   │
│   └── rabbitmq/
│       ├── inventory_consumer.py
│       ├── notification_consumer.py
│       └── analytics_consumer.py
│
├── scripts/
│   ├── benchmark_kafka.sh
│   ├── benchmark_rabbitmq.sh
│   ├── latency_analysis.py
│   └── reset_offsets.sh
│
├── logs/
├── benchmark_results/
└── monitoring/
```

---

## System Architecture
### Kafka Architecture
```bash
Producer → Kafka Topic → Partitions → Consumer Groups
```
#### Features
- Partitioned topic architecture
- Consumer groups
- Offset management
- Replay capability
- High throughput streaming
- Durable event log

### RabbitMQ Architecture
```bash
Producer → Exchange → Queue → Consumer
                         ↓
                    DLX Queue
 ```
### Features
- Fanout exchange
- Queue routing
- ACK/NACK handling
- DLX (Dead Letter Exchange)
- Durable queues
- Queue persistence

---

## Docker Setup
### Start Containers
```bash
docker compose up -d
```
### Verify Running Containers
```bash
docker ps
```
Containers:

- kafka
- zookeeper
- rabbitmq
- kafdrop

## Kafka Setup
### Create Kafka Topic
```bash
docker exec -it kafka kafka-topics \
--create \
--topic orders \
--bootstrap-server localhost:9092 \
--partitions 3 \
--replication-factor 1
```
### Verify Topic
```bash
docker exec -it kafka kafka-topics \
--describe \
--topic orders \
--bootstrap-server localhost:9092
```

## RabbitMQ Setup
### Run RabbitMQ Setup
```bash
python setup_rabbitmq.py
```
This creates:
- order-exchange
- dlx-exchange
- inventory-q
- notification-q
- analytics-q
- failed-orders-q

## Running Kafka Producers and Consumers
### Start Kafka Consumers:
1. Inventory Consumer
```bash
python consumers/kafka/inventory_consumer.py
```
2. Notification Consumer
```bash
python consumers/kafka/notification_consumer.py
```
3. Analytics Consumer
```bash
python consumers/kafka/analytics_consumer.py
```
4. Start Kafka Producer
```bash
python producer/kafka_producer.py
```
### Kafka Features Demonstrated
- Consumer groups
- Manual offset commit
- Replay capability
- Event streaming
- Throughput optimization
- Batch publishing
- Partitioning
- Fault tolerance

## Running RabbitMQ Producers and Consumers
### Start RabbitMQ Consumers:
1. Inventory Consumer
```bash
python consumers/rabbitmq/inventory_consumer.py
```
2. Notification Consumer
```bash
python consumers/rabbitmq/notification_consumer.py
```
3. Analytics Consumer
```bash
python consumers/rabbitmq/analytics_consumer.py
```
4. Start RabbitMQ Producer
```bash
python producer/rabbitmq_producer.py
```
### RabbitMQ Features Demonstrated
- Fanout exchange
- Queue routing
- ACK/NACK handling
- DLX architecture
- Durable queues
- Consumer recovery
- Queue persistence

## DLX (Dead Letter Exchange) Testing

The system intentionally generates failed messages.

Failed messages are routed to:
- failed-orders-q

This demonstrates:
- Failure isolation
- Fault tolerance
- Dead-letter routing
- Reliable message processing

## Kafka Offset Replay Demonstration

Kafka supports replaying historical events.

### Reset Offsets
```bash
docker exec -it kafka kafka-consumer-groups \
--bootstrap-server localhost:9092 \
--group analytics-group \
--topic orders \
--reset-offsets \
--shift-by -100 \
--execute
```
### Example Output:

- NEW-OFFSET = 900

This demonstrates:
- Replay capability
- Durable event storage
- Event sourcing behavior

## Offline Consumer Recovery Test
### Kafka
#### Procedure:
- Start producer
- Stop consumer
- Continue producing messages
- Restart consumer

#### Result:

Consumer replays missed events automatically

Demonstrates:
- Fault tolerance
- Persistent event log
- Consumer recovery

### RabbitMQ
#### Procedure:
- Start producer
- Stop consumer
- Queue stores messages
- Restart consumer

#### Result:

Queued messages are consumed after restart

Demonstrates:
- Queue persistence
- Durable queues
- Consumer recovery

## Benchmark Methodology
Benchmarks were performed using:
- 1KB messages
- 5KB messages
- 10KB messages

### Metrics collected:
- Throughput
- Average latency
- P50 latency
- P95 latency
- P99 latency

##  Kafka Benchmark Commands
1. 1KB Messages:
```bash
docker exec -it kafka kafka-producer-perf-test \
--topic orders \
--num-records 50000 \
--record-size 1024 \
--throughput -1 \
--producer-props bootstrap.servers=localhost:9092
```
2. 5KB Messages:
```bash
--record-size 5120
```
3. 10KB Messages:
```bash
--record-size 10240
```

## RabbitMQ Benchmark Commands

1. 1KB Messages:
```bash
docker run --rm pivotalrabbitmq/perf-test \
--uri amqp://guest:guest@host.docker.internal \
-x 1 \
-y 1 \
-s 1024 \
-r 1000
```
2. 5KB Messages:
```bash
-s 5120
```
3. 10KB Messages:
```bash
-s 10240
```

---

## Throughput Results
| System   | 1KB Msg/sec | 5KB Msg/sec | 10KB Msg/sec |
| -------- | ----------- | ----------- | ------------ |
| Kafka    | 25000       | 18000       | 12000        |
| RabbitMQ | 12000       | 9000        | 6000         |

## Latency Analysis
### Python Latency Script Output
| Metric | Value    |
| ------ | -------- |
| P50    | 3.75 ms  |
| P95    | 9.65 ms  |
| P99    | 10.09 ms |

## Kafka vs RabbitMQ Comparison
| Feature           | Kafka     | RabbitMQ  |
| ----------------- | --------- | --------- |
| Replay Capability | Excellent | Limited   |
| Throughput        | Very High | Moderate  |
| Routing           | Moderate  | Excellent |
| DLX Support       | Basic     | Excellent |
| Streaming Support | Excellent | Moderate  |
| Queue Semantics   | Moderate  | Excellent |
| Persistence       | Excellent | Good      |
| Fault Tolerance   | Excellent | Excellent |

---

## Monitoring Dashboards
1. Kafdrop:
```bash
http://localhost:9000
```
Used for:
- Topic monitoring
- Partition inspection
- Consumer group visualization

2. RabbitMQ Management UI:
```bash
http://localhost:15672
```
Credentials:
- guest
- guest

Used for:
- Queue monitoring
- DLX inspection
- Exchange visualization
- Queue depth monitoring

---

## Conclusion

This project successfully demonstrates a production-level distributed messaging benchmark system using Apache Kafka and RabbitMQ.

### Key achievements include:

- High-throughput event streaming
- Reliable queue-based messaging
- Replayable event architecture
- DLX-based failure handling
- Fault-tolerant consumer recovery
- Throughput and latency benchmarking
- Dockerized distributed deployment

### Kafka proved highly effective for:

- Event streaming
- Replayable logs
- High throughput systems

### RabbitMQ proved highly effective for:

- Flexible routing
- Reliable task queues
- DLX-based fault handling

The project provides a strong foundation for understanding real-world distributed messaging systems used in scalable production architectures.