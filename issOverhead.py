import requests
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from matplotlib.animation import FuncAnimation
from math import radians, sin, cos, sqrt, atan2
from datetime import timedelta
import numpy as np
from skyfield.api import load, wgs84

# ---------------- Haversine Function ----------------
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius (km)
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return 2 * R * atan2(sqrt(a), sqrt(1 - a))

# ---------------- Observer Location ----------------
my_lat, my_lon = 28.6139, 77.2090   # New Delhi, India
observer = wgs84.latlon(my_lat, my_lon)

# ---------------- SKYFIELD: Predict next ISS pass ----------------
ts = load.timescale()
satellites = load.tle_file('https://celestrak.com/NORAD/elements/stations.txt')
iss = [s for s in satellites if 'ISS' in s.name][0]

t0 = ts.now()
t1 = ts.utc(t0.utc_datetime() + timedelta(days=1))
time_grid = ts.utc(t0.utc_datetime() + np.arange(0, 24*3600, 10)*timedelta(seconds=1))

altitudes = []
for t in time_grid:
    topocentric = (iss - observer).at(t)
    alt, az, dist = topocentric.altaz()
    altitudes.append(alt.degrees)

altitudes = np.array(altitudes)

# Find rise, set, and max altitude
rise_index = np.where((altitudes[:-1] <= 0) & (altitudes[1:] > 0))[0][0]
set_index  = np.where((altitudes[:-1] > 0) & (altitudes[1:] <= 0))[0][0]
risetime = time_grid[rise_index]
settime  = time_grid[set_index]
max_index = np.argmax(altitudes[rise_index:set_index+1]) + rise_index
max_altitude = altitudes[max_index]

# ---------------- Setup Map ----------------
fig = plt.figure(figsize=(12,6))
ax = plt.axes(projection=ccrs.PlateCarree())
ax.add_feature(cfeature.BORDERS, edgecolor='black')
ax.add_feature(cfeature.COASTLINE, edgecolor='black')
ax.add_feature(cfeature.LAND, facecolor='lightgray')
ax.add_feature(cfeature.OCEAN, facecolor='lightblue')
ax.set_global()

# Plot observer location
ax.plot(my_lon, my_lat, 'bo', markersize=6, label="You")

# ISS marker and line connecting to observer
iss_marker, = ax.plot([], [], 'ro', markersize=8, label="ISS")
line, = ax.plot([], [], 'g--', linewidth=1)

# Texts for info
distance_text = ax.text(100, -80, '', fontsize=10, color='darkgreen')

# 🌍 Show detailed next pass info on map
pass_info = (
    f"Next ISS Pass:\n"
    f"Rise: {risetime.utc_datetime():%Y-%m-%d %H:%M UTC}\n"
    f"Set : {settime.utc_datetime():%Y-%m-%d %H:%M UTC}\n"
    f"Max Alt: {max_altitude:.1f}°"
)
pass_text = ax.text(100, -60, pass_info, fontsize=10, color='purple', va='bottom', ha='left')

def update(frame):    
    data = requests.get('https://api.wheretheiss.at/v1/satellites/25544').json()
    iss_lat, iss_lon = data['latitude'], data['longitude']  
    iss_marker.set_data([iss_lon], [iss_lat])  
    line.set_data([my_lon, iss_lon], [my_lat, iss_lat])
    dist = haversine(my_lat, my_lon, iss_lat, iss_lon)
    distance_text.set_text(f"Distance to ISS: {dist:.2f} km")

    return iss_marker, line, distance_text, pass_text

# ---------------- Run Animation ----------------
ani = FuncAnimation(fig, update, interval=1000, cache_frame_data=False)
plt.legend(loc='lower left')
plt.title("Live ISS Tracker")
plt.show()
