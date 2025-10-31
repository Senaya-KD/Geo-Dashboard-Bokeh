
# Sri Lanka Air Quality Dashboard using Bokeh Server

import geopandas as gpd
import pandas as pd
from bokeh.io import curdoc
from bokeh.models import (
    GeoJSONDataSource, LinearColorMapper, ColorBar, HoverTool, WMTSTileSource
)
from bokeh.plotting import figure
from bokeh.layouts import column

# STEP 1: Load district GeoJSON map

geo_path = "app/data/geoBoundaries-LKA-ADM2.geojson"
districts = gpd.read_file(geo_path)
print(" GeoJSON districts loaded:", len(districts))
print("GeoJSON columns:", districts.columns.tolist())
print("Example district names:", districts["shapeName"].head().tolist())

# STEP 2: Load Excel dataset

excel_path = "app/data/air_quality_sri_lanka.xlsx"
data = pd.read_excel(excel_path)
print("\n Excel data loaded:", len(data))
print("Excel columns:", data.columns.tolist())
print("Example Excel rows:\n", data.head())

# STEP 3: Ensure matching names
# If Excel names are like “Kandy” and GeoJSON has “Kandy District”,
# we append “ District” to match automatically.

if not data["District"].str.contains("District").any():
    data["District"] = data["District"] + " District"

# STEP 4: Merge GeoJSON with Excel data

merged = districts.merge(data, left_on="shapeName", right_on="District", how="left")
print("\n Merged rows:", len(merged))
print("Columns after merge:", merged.columns.tolist())
print(merged[["shapeName", "PM25"]].head())

# STEP 5: Check for missing matches

if merged["PM25"].isna().all():
    print(" WARNING: All PM2.5 values are missing! Check district name matching.")
else:
    print(" PM2.5 values merged successfully.")

# STEP 6: Convert to Web Mercator (for mapping)

merged = merged.to_crs(epsg=3857)

# STEP 7: Prepare GeoJSONDataSource for Bokeh

geo_source = GeoJSONDataSource(geojson=merged.to_json())

# STEP 8: Create color mapper (for choropleth)

mapper = LinearColorMapper(
    palette="Viridis256",
    low=float(merged["PM25"].min()),
    high=float(merged["PM25"].max())
)

# STEP 9: Create the figure

p = figure(
    title="Sri Lanka Air Quality (PM2.5 by District)",
    x_axis_type="mercator",
    y_axis_type="mercator",
    width=900,
    height=600
)

# guaranteed working OSM basemap
tile_source = WMTSTileSource(
    url="https://a.tile.openstreetmap.org/{Z}/{X}/{Y}.png"
)
p.add_tile(tile_source)

# STEP 10: Plot polygons

p.patches(
    'xs', 'ys',
    source=geo_source,
    fill_color={'field': 'PM25', 'transform': mapper},
    line_color="black",
    line_width=0.5,
    fill_alpha=0.7
)

# STEP 11: Add hover tool

p.add_tools(HoverTool(tooltips=[("District", "@shapeName"), ("PM2.5", "@PM25")]))

# STEP 12: Add color bar legend

color_bar = ColorBar(color_mapper=mapper, title="PM2.5 Level (µg/m³)", label_standoff=8)
p.add_layout(color_bar, 'right')

# STEP 13: Set the initial view to Sri Lanka
# approximate center and zoom for Sri Lanka in Web Mercator
p.x_range.start = 8900000
p.x_range.end   = 10000000
p.y_range.start = 760000
p.y_range.end   = 1300000

# STEP 14: Add to Bokeh document

curdoc().add_root(column(p))
curdoc().title = "Sri Lanka Air Quality Dashboard"

print("\n Dashboard loaded — open http://localhost:5006/app in your browser.")
