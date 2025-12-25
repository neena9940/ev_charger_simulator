import json
import time
import random
import traceback
from datetime import datetime
import paho.mqtt.client as mqtt
import os

def load_config():
    if os.path.exists("config.json"):
        with open("config.json", "r") as f:
            config = json.load(f)
            return config
    return {"device_id": "default"}

def get_power_status():
    config = load_config()
    return{
        "timestamp": datetime.now().isoformat(),
        "device_id": config["device_id"],
        "voltage_v": 230,
        "current_a": round(random.uniform(0.0, 16), 1),
        "temperature_c": random.randint(30, 50),
        "is_charging": random.choice([True, False]),
        "firmware_version": config.get("firmware_version", "1.0.0"),
    }

# send to mqtt
def send_to_mqtt():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "V2C_Simulator")
    try:
        client.connect("test.mosquitto.org", 1883, 60)
        status = get_power_status()
        client.publish("v2c_charger/status", json.dumps(status))
        print (f"Sent status to MQTT: {status}")
    except Exception as e:
        print (f"MQTT Error: {e}")
    finally:
        client.disconnect()

if __name__ == "__main__":
    print ("EV Charger Simulator - Sending mock data to MQTT every 10 sec")
    print ("Topic: v2c/charger/status on test.mosquitto.org")
    while True:
        send_to_mqtt()
        time.sleep(10)

