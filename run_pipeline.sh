#!/bin/bash

# 1️⃣ Activate Python venv
echo "Activating virtual environment..."
source venv/bin/activate

# 2️⃣ Start Docker containers
echo "Starting Docker services..."
docker compose up -d

# 3️⃣ Wait for Kafka to be ready
echo "Waiting for Kafka to be ready on port 9092..."
while ! nc -z localhost 9092; do
  sleep 1
done
echo "Kafka is ready!"

# 4️⃣ Run Kafka producer & consumer
echo "Starting Kafka producer..."
python kafka/producer.py &

echo "Starting Kafka consumer..."
python kafka/consumer.py &

# 5️⃣ Run FastAPI server
echo "Starting FastAPI..."
uvicorn fastapi_app.main:app --reload &

# 6️⃣ Run PySpark batch transformation
echo "Running PySpark batch job..."
python spark/transform_weather.py

echo "Weather pipeline is running successfully!"
