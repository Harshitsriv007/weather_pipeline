from kafka import KafkaConsumer
import json
import psycopg2

consumer = KafkaConsumer(
    "weather_topic",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

conn = psycopg2.connect("dbname=weatherdb user=postgres password=postgres host=localhost")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS weather_data (
    city VARCHAR(50),
    temp FLOAT,
    humidity INT
)
""")
conn.commit()

for msg in consumer:
    data = msg.value
    cur.execute("INSERT INTO weather_data (city, temp, humidity) VALUES (%s,%s,%s)",
                (data["city"], data["temp"], data["humidity"]))
    conn.commit()
