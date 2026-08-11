import time
import random
import json
import sys
from kafka import KafkaProducer

broker = sys.argv[1] if len(sys.argv) > 1 else 'localhost:9092'

# Wait for Kafka to be ready
connected = False
print(f"Connecting to Kafka at {broker}...")
while not connected:
    try:
        producer = KafkaProducer(
            bootstrap_servers=[broker],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        connected = True
        print(f"Connected to Kafka at {broker}")
    except Exception as e:
        print(f"Waiting for Kafka at {broker}... ({e})")
        time.sleep(2)

event_id = 1
messages = ["important", "normal", "critical"]

print("Starting to generate events...")
while True:
    now = int(time.time() * 1000)
    # Simulate allowed lateness / out of order
    offset = random.randint(0, 10000) if random.random() < 0.2 else 0
    timestamp = now - offset
    msg = random.choice(messages)
    
    event = {
        "id": event_id,
        "timestamp": timestamp,
        "message": msg
    }
    
    producer.send('flink-events', value=event)
    event_id += 1
    
    # Random intervals for event generation
    if random.random() < 0.1:
        time.sleep(0.01) # Burst
    else:
        time.sleep(random.uniform(0.1, 0.5))
