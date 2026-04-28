#!/usr/bin/env python3
"""
Generate synthetic location trajectory data for multiple users.

Output:
 - data/locations.csv with fields:
    user_id, lat, lon, timestamp, cluster_id

Each user has a few favorite POIs (clusters) and generates points around them.
"""
import os
import csv
import random
from datetime import datetime, timedelta
import math

OUT_DIR = os.path.join(os.path.dirname(__file__))

NUM_USERS = 120
POINTS_PER_USER = 200
POIS_PER_USER = 3  # number of centers per user
RANDOM_SEED = 42

# Geographic bounding box (roughly a city)
BASE_LAT = 37.75
BASE_LON = -122.45


def gaussian_point(center_lat, center_lon, sigma_meters=100):
    """
    Approximate Gaussian point around a center. Convert meters to degrees roughly.
    1 deg latitude ~ 111km. 1 deg longitude ~ 111km * cos(lat)
    """
    # convert meters to degrees
    lat_noise = random.gauss(0, sigma_meters / 111000.0)
    lon_noise = random.gauss(0, sigma_meters / (111000.0 * math.cos(math.radians(center_lat)) + 1e-9))
    return center_lat + lat_noise, center_lon + lon_noise


def make_user_centers(base_lat, base_lon, k=3, spread_m=3000):
    centers = []
    for _ in range(k):
        # sample a center within spread_m radius
        theta = random.random() * 2 * math.pi
        r = random.random() * spread_m
        dlat = (r * math.cos(theta)) / 111000.0
        dlon = (r * math.sin(theta)) / (111000.0 * math.cos(math.radians(base_lat)) + 1e-9)
        centers.append((base_lat + dlat, base_lon + dlon))
    return centers


def generate_dataset(num_users=NUM_USERS, points_per_user=POINTS_PER_USER, out_dir=OUT_DIR):
    random.seed(RANDOM_SEED)
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    cluster_id_counter = 0
    for user_id in range(1, num_users + 1):
        centers = make_user_centers(BASE_LAT, BASE_LON, k=POIS_PER_USER, spread_m=2000)
        # assign cluster ids unique across dataset
        center_ids = []
        for c in centers:
            cluster_id_counter += 1
            center_ids.append(cluster_id_counter)
        # generate points
        t0 = datetime.utcnow() - timedelta(days=180)
        for i in range(points_per_user):
            # pick a center with some probability
            choice = random.choices(range(len(centers)), weights=[0.6, 0.3, 0.1], k=1)[0]
            c_lat, c_lon = centers[choice]
            lat, lon = gaussian_point(c_lat, c_lon, sigma_meters=random.choice([30, 80, 200]))
            timestamp = (t0 + timedelta(minutes=random.randint(0, 60 * 24 * 180))).isoformat()
            rows.append({
                "user_id": user_id,
                "lat": lat,
                "lon": lon,
                "timestamp": timestamp,
                "cluster_id": center_ids[choice]
            })
    path = os.path.join(out_dir, "locations.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["user_id", "lat", "lon", "timestamp", "cluster_id"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Generated synthetic dataset: {path} ({len(rows)} rows)")
    return path


if __name__ == "__main__":
    generate_dataset()