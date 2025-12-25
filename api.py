from fastapi import FastAPI
import json
import os

app = FastAPI()
CHARGING = False # simulated state

@app.post("/start_charging")
def start_charging():
    global CHARGING
    CHARGING = True
    return {"message": "Charging started", "device_id": get_device_id()}


@app.post("/stop_charging")
def stop_charging():
    global CHARGING
    CHARGING = False
    return {"message": "Charging stopped", "device_id": get_device_id()}

@app.get("/status")
def get_status():
    config = load_config()
    return{
        "is_charging": CHARGING,
        "firmware_version": config["firmware_version"],
        "max_current_amps": config["max_current_amps"],
        "device_id": config["device_id"],
    }

def load_config():
    if os.path.exists("config.json"):
        with open("config.json", "r") as f:
            return json.load(f)

def get_device_id():
    config = load_config()
    return config.get("device_id", "unknown")



