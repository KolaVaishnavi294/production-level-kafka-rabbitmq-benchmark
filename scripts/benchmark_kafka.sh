docker exec -it kafka kafka-producer-perf-test \
--topic orders \
--num-records 50000 \
--record-size 1024 \
--throughput -1 \
--producer-props bootstrap.servers=localhost:9092