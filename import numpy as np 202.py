import numpy as np
from datetime import datetime, timedelta

# Constants for helical MJO model
R = 0.5  # Radius (MJO amplitude, normalized, ~0.5-1 for weak MJO)
P = 5.0  # Pitch (propagation speed, m/s)
PHASE_COUNT = 8  # MJO phases
CYCLE_DAYS = 45  # Average MJO cycle (30-60 days)
DAMPING_FACTOR = 0.9  # Damping for stability

# Initialize MJO state (July 11, 2025)
start_date = datetime(2025, 7, 11)
current_phase = 4  # Current MJO phase (4-5, Maritime Continent)
theta = 2 * np.pi * current_phase / PHASE_COUNT  # Angular position (radians)

# Helical trajectory function
def helical_trajectory(r, p, theta, delta_t, damping):
    """Calculate phase shift and differential arc length with damping."""
    d_theta = 2 * np.pi / (CYCLE_DAYS * 24 * 3600) * delta_t  # Angular increment (seconds)
    d_prime = np.sqrt((r * d_theta)**2 + (p / (2 * np.pi))**2)  # Arc length differential
    delta_phi = abs(d_theta * damping)  # Damped phase shift
    return delta_phi, d_prime

# Forecast for July 11-12, 2025
forecast_days = 2
current_time = start_date
mjo_forecast = []

for day in range(forecast_days):
    delta_t = 24 * 3600  # Time step (1 day in seconds)
    delta_phi, d_prime = helical_trajectory(R, P, theta, delta_t, DAMPING_FACTOR)
    
    # Update phase and angular position
    theta += delta_phi
    current_phase = (current_phase + delta_phi / (2 * np.pi / PHASE_COUNT)) % PHASE_COUNT
    current_time += timedelta(days=1)
    
    # Store forecast
    mjo_forecast.append({
        "date": current_time.strftime("%Y-%m-%d"),
        "phase": round(current_phase, 2),
        "delta_phi": round(delta_phi, 4),
        "d_prime": round(d_prime, 4)
    })

# Output forecast
for entry in mjo_forecast:
    print(f"Date: {entry['date']}, MJO Phase: {entry['phase']}, "
          f"Delta Phi: {entry['delta_phi']}, d': {entry['d_prime']}")