"""
Privacy utilities for location data.

Implemented mechanisms:
 - laplace_noise_point: independent Laplace noise on lat & lon (local DP)
 - simple additive secret sharing demo (split into shares and recombine)
"""
import numpy as np
import math
import random
from typing import Tuple, List


def laplace_sample(scale: float) -> float:
    u = random.random() - 0.5
    return -scale * math.copysign(1.0, u) * math.log(1.0 - 2.0 * abs(u))


def add_laplace_noise(lat: float, lon: float, epsilon: float, sensitivity_meters: float = 100.0) -> Tuple[float, float]:
    """
    Add independent Laplace noise to latitude and longitude.
    sensitivity_meters: expected maximum displacement (meters) that one record can change.
    We convert sensitivity_meters to degrees roughly:
      lat_deg = meters / 111000
      lon_deg = meters / (111000 * cos(lat))
    scale = sensitivity / epsilon
    """
    # convert sensitivity to degrees using latitude for lon conversion
    lat_sens = sensitivity_meters / 111000.0
    lon_sens = sensitivity_meters / (111000.0 * max(1e-6, math.cos(math.radians(lat))))
    scale_lat = lat_sens / max(1e-9, epsilon)
    scale_lon = lon_sens / max(1e-9, epsilon)
    noisy_lat = lat + laplace_sample(scale_lat)
    noisy_lon = lon + laplace_sample(scale_lon)
    return noisy_lat, noisy_lon


def add_gaussian_noise_to_vector(vec: np.ndarray, sigma: float) -> np.ndarray:
    noise = np.random.normal(loc=0.0, scale=sigma, size=vec.shape)
    return vec + noise


def split_additive_shares(value: float, n_shares: int = 3) -> List[float]:
    """
    Simple additive secret sharing for a scalar value. Returns n_shares floats that sum to value.
    """
    shares = [random.uniform(-1e6, 1e6) for _ in range(n_shares - 1)]
    final = value - sum(shares)
    shares.append(final)
    return shares


def recombine_shares(shares: List[float]) -> float:
    return sum(shares)