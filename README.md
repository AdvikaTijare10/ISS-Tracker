# ISS-Tracker
# 🛰️ Live ISS Tracker (International Space Station)

This Python project visualizes the **real-time position of the International Space Station (ISS)** on a world map using **Matplotlib** and **Cartopy**.  
It also calculates the next visible pass of the ISS over a given observer location (default: **New Delhi, India**) and displays the live distance between you and the ISS.

---

## 🚀 Features

- 🌍 Real-time ISS position tracking using the [WhereTheISS.at API](https://wheretheiss.at)
- 📡 Visualization on a world map using `matplotlib` and `cartopy`
- 📈 Calculates the next ISS **rise**, **set**, and **maximum altitude** times for your location
- 🔄 Live animation updating every second
- 📏 Displays current distance from your location to the ISS in kilometers

---

## 🧰 Requirements

Before running the script, make sure you have the following Python libraries installed:

```bash
pip install requests matplotlib cartopy skyfield numpy
```

🗺️ How It Works

-- The script loads the Two-Line Element (TLE) data for satellites from CelesTrak

-- It identifies the ISS object among the loaded satellites.

-- It calculates the next pass (rise, set, and max altitude) of the ISS over your location using the Skyfield library.

-- It uses the WhereTheISS.at API to fetch the ISS’s real-time position (latitude & longitude).

-- A live Matplotlib + Cartopy world map is displayed:

   🔵 Blue dot → Your location
    
   🔴 Red dot → ISS position
    
   🟢 Dashed line → Line between you and the ISS

-- The animation updates every second to show the ISS’s movement and the current distance.

## Change Observer Location

To track the ISS from your own city, update these lines in the script:

my_lat, my_lon = 28.6139, 77.2090  # New Delhi, India

Replace with your own latitude and longitude (you can find them via Google Maps).

## Run the script
``` bash
python issOverhead.py
```
## Data Sources

CelesTrak
 — For satellite orbital elements (TLE data)
WhereTheISS.at API
 — For real-time ISS position
