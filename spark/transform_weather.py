from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("WeatherBatch").getOrCreate()

df = spark.read.format("jdbc").options(
    url="jdbc:postgresql://localhost:5432/weatherdb",
    driver="org.postgresql.Driver",
    dbtable="weather_data",
    user="postgres",
    password="postgres"
).load()

df.groupBy("city").avg("temp").show()
spark.stop()
# uvicorn fastapi_app.main:app --reload
