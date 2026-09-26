import numpy as np
from datetime import datetime, timedelta

# Constants for helical MJO model
R = 0.5  # Radius (MJO amplitude, normalized)
P = 5.0  # Pitch (propagation speed, m/s)
PHASE_COUNT = 8  # MJO phases
CYCLE_DAYS = 45  # Average MJO cycle
DAMPING_FACTOR = 0.9  # Damping for stability
SIGMA_AO = 0.15  # AO standard deviation
K_SCALE = 0.5  # AO scaling factor

# Initialize MJO state (July 11, 2025)
start_date = datetime(2025, 7, 11)
current_phase = 4  # Current MJO phase (4-5)
theta = 2 * np.pi * current_phase / PHASE_COUNT  # Angular position (radians)

# Modified helical trajectory function with AO
def helical_trajectory_ao(r, p, theta, delta_t, damping, sigma_ao, k):
    """Calculate phase shift and modified differential arc length with AO."""
    d_theta = 2 * np.pi / (CYCLE_DAYS * 24 * 3600) * delta_t  # Angular increment
    d_prime = np.sqrt((r * d_theta)**2 + (p / (2 * np.pi))**2)  # Base arc length
    d_prime_new = d_prime * (1 + k * sigma_ao)  # Modified with AO variability
    delta_phi = abs(d_theta * damping) * (1 + k * sigma_ao)  # Damped phase shift
    return delta_phi, d_prime_new

# Forecast for July 11-12, 2025
forecast_days = 2
current_time = start_date
mjo_forecast = []

for day in range(forecast_days):
    delta_t = 24 * 3600  # Time step (1 day in seconds)
    delta_phi, d_prime_new = helical_trajectory_ao(R, P, theta, delta_t, DAMPING_FACTOR, SIGMA_AO, K_SCALE)
    
    # Update phase and angular position
    theta += delta_phi
    current_phase = (current_phase + delta_phi / (2 * np.pi / PHASE_COUNT)) % PHASE_COUNT
    current_time += timedelta(days=1)
    
    # Store forecast
    mjo_forecast.append({
        "date": current_time.strftime("%Y-%m-%d"),
        "phase": round(current_phase, 2),
        "delta_phi": round(delta_phi, 4),
        "d_prime_new": round(d_prime_new, 4)
    })

# Output forecast
for entry in mjo_forecast:
    print(f"Date: {entry['date']}, MJO Phase: {entry['phase']}, "
          f"Delta Phi: {entry['delta_phi']}, d'_new: {entry['d_prime_new']}")