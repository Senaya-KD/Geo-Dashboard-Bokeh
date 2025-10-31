# 🌍 Sri Lanka Air Quality Geo Dashboard (Bokeh Server)

### 📊 Coursework Project — Advanced Plotting with Bokeh Server  
**Institute:** National Institute of Business Management (NIBM), Sri Lanka  
**Programme:** Higher National Diploma in Data Science (HNDDS)  
**Student:** K.D.Senaya Amarasinghe.

---

## 🎯 Project Purpose
The purpose of this project is to design and develop an **interactive geospatial dashboard** using the **Bokeh Server** framework to visualize and analyze **PM2.5 air quality levels** across the districts of **Sri Lanka**.  
It aims to help users explore spatial pollution variations through an interactive map that combines real-world data and geospatial boundaries.

---

## 🧩 Features
 Real-time interactive map (zoom, pan, hover)  
Choropleth-style visualization showing PM2.5 air pollution levels  
Hover tooltips displaying district name & PM2.5 value  
Color legend representing air quality intensity  
Hosted using Bokeh Server for live interactivity  

---

## 🗺️ Data Sources
- **Geospatial Data:** `geoBoundaries-LKA-ADM2.geojson` — Sri Lanka administrative district boundaries (Level 2).  
- **Air Quality Data:** `air_quality_sri_lanka.xlsx` — PM2.5 (µg/m³) readings per district (2024 dataset).

Both datasets are integrated using the **GeoPandas** and **Pandas** libraries.

---

## ⚙️ Technologies Used
| Category | Tools & Libraries |
|-----------|------------------|
| Visualization | Bokeh Server |
| Geospatial Processing | GeoPandas |
| Data Handling | Pandas, OpenPyXL |
| Mapping | WMTSTileSource (OpenStreetMap) |
| Environment | Python 3.10, VS Code |

---

## How to Run the Project

### Clone the Repository
```bash
git clone https://github.com/Senaya-KD/Geo-Dashboard-Bokeh.git
cd Geo-Dashboard-Bokeh/app
