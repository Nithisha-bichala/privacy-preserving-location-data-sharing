import json
import paho.mqtt.client as mqtt
import numpy as np

BROKER = "localhost"
PORT = 1883
TOPIC = "location/data"

def anonymize(lat, lon):
    lat_a = lat + np.random.normal(0, 0.01)
    lon_a = lon + np.random.normal(0, 0.01)
    return lat_a, lon_a

def on_connect(client, userdata, flags, rc):
    print("Connected")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())

    lat = data["latitude"]
    lon = data["longitude"]

    lat_a, lon_a = anonymize(lat, lon)

    print("\n📡 Received:", data)
    print("🔐 Anonymized:", {"lat": lat_a, "lon": lon_a})

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)

print("Listening...")
client.loop_forever()