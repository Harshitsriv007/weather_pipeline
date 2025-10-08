from fastapi import FastAPI, HTTPException, Query
import psycopg2
from psycopg2.extras import RealDictCursor


app = FastAPI()
conn = psycopg2.connect("dbname=weatherdb user=postgres password=postgres host=localhost port=5432")
cur = conn.cursor(cursor_factory=RealDictCursor)

@app.get("/weather")
def get_weather(city: str = Query(None, description="Name of the city")):
    try:
        if city:
            cur.execute(
            "SELECT city, AVG(temp) as avg_temp, AVG(humidity) as avg_humidity "
            "FROM weather_data WHERE LOWER(city) = LOWER(%s) GROUP BY city", (city,)
            )
        else:
            cur.execute(
                "SELECT city, AVG(temp) as avg_temp, AVG(humidity) as avg_humidity "
                "FROM weather_data GROUP BY city"
            )
        
        results = cur.fetchall()
        if not results:
            raise HTTPException(status_code=404, detail="City not found")
        
        return results

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))