from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

cities = ["London", "New York", "Tokyo"]

while True:
    for city in cities:
        message = {"city": city, "temp": 20, "humidity": 50}
        producer.send("weather_topic", message)
    time.sleep(10)
