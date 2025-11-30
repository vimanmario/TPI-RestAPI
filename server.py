from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import statistics

app = FastAPI()

INITIAL = 10
values = []

class Data(BaseModel):
    value: float

@app.post("/data")
def receive_data(data: Data):
    global values
    v = data.value

    if len(values) < INITIAL:
        values.append(v)
        return {"status": "normal"}

    mean = statistics.mean(values[:INITIAL])
    stdev = statistics.stdev(values[:INITIAL])

    if abs(v - mean) > 3 * stdev:
        print(f"⚠️ Anomalie detectată: {v}")
        return {"status": "anomaly", "value": v}

    values.append(v)
    return {"status": "normal"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
