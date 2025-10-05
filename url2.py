import requests
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from matplotlib.animation import FuncAnimation
from math import radians, sin, cos, sqrt, atan2

#calculates the shortest distance between 2 points considering the spherical geometry
def haversine(lat1, lon1, lat2, lon2):
    R = 6371 
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return 2 * R * atan2(sqrt(a), sqrt(1 - a))

#Observer location
my_lat, my_lon = 28.6139, 77.2090 

# plotting a political world map 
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

# Text displaying distance between observer and ISS
distance_text = ax.text(100, -80, '', fontsize=10, color='darkgreen')

# Update function for animation 
def update(frame):    
    data = requests.get('https://api.wheretheiss.at/v1/satellites/25544').json()
    iss_lat, iss_lon = data['latitude'], data['longitude']  
    iss_marker.set_data([iss_lon], [iss_lat])  
    line.set_data([my_lon, iss_lon], [my_lat, iss_lat])
    dist = haversine(my_lat, my_lon, iss_lat, iss_lon)
    distance_text.set_text(f"Distance to ISS: {dist:.2f} km")

    return iss_marker, line, distance_text

# matplotlib function which gets called every 1sec for real-time iss position updates, cache_frame_data prevents from storing previous frame's data 
ani = FuncAnimation(fig, update, interval=1000, cache_frame_data=False)

# Legend
plt.legend(loc='lower left')
plt.title("Live ISS Tracker")
plt.show()
