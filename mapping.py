import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
import folium

from shapely.geometry import box

chester_lat = 53.19
chester_lon = -2.89
region_size_x = 0.45
region_size_y = 0.30

bbox = box(
    chester_lon - region_size_x,
    chester_lat - region_size_y,
    chester_lon + region_size_x,
    chester_lat + region_size_y
)

print("reading file")
gdf = gpd.read_file(r"C:\Users\charl\Downloads\Lower_layer_Super_Output_Areas_December_2021_Boundaries_EW_BSC_V4_6453788336260919790.gpkg")
schools = gpd.read_file("schools.csv")
schools_gdf = gpd.GeoDataFrame(schools, geometry=gpd.points_from_xy(
        schools["Easting"],
        schools["Northing"]
    ),
    crs="EPSG:27700"
)
print("projecting chester bounding box")
bbox_file = gpd.GeoSeries([bbox], crs=4326).to_crs(gdf.crs)[0]
gdf_chester = gdf[gdf.intersects(bbox_file)]
gdf_schools = schools_gdf[schools_gdf.intersects(bbox_file)]
#gdf_chester.to_csv("chesterLSOA21CD.csv", index=False)
print("loading supplementary data")
imd = pd.read_csv("chesterLSOA21CB_IMD_data.csv")
print(imd.head())
print("joining supplementary data")
gdf_chester = gdf_chester.merge(imd, on="LSOA21CD", how="left")
print(gdf_chester.head())
print("converting projection")
gdf_wgs = gdf_chester.to_crs(epsg=4326)
school_wgs = gdf_schools.to_crs(epsg=4326)
primary_schools = gdf_schools[gdf_schools["PhaseOfEducation"] == "Primary"]
primary_schools_wgs = primary_schools.to_crs(epsg=4326)
imd_10 = gdf_wgs[gdf_wgs["IMDDecile"] == 1]
imd_20 = gdf_wgs[gdf_wgs["IMDDecile"] == 2]
imd_30 = gdf_wgs[gdf_wgs["IMDDecile"] == 3]
imd_40 = gdf_wgs[gdf_wgs["IMDDecile"] == 4]
imd_50 = gdf_wgs[gdf_wgs["IMDDecile"] == 5]
imd_60 = gdf_wgs[gdf_wgs["IMDDecile"] == 6]
imd_70 = gdf_wgs[gdf_wgs["IMDDecile"] == 7]
imd_80 = gdf_wgs[gdf_wgs["IMDDecile"] == 8]
imd_90 = gdf_wgs[gdf_wgs["IMDDecile"] == 9]
imd_100 = gdf_wgs[gdf_wgs["IMDDecile"] == 10]
imd_wales = gdf_wgs[gdf_wgs["LSOA21CD"].str.startswith("W")]
imd_england = gdf_wgs[gdf_wgs["LSOA21CD"].str.startswith("E")]
print("set base map")
m = folium.Map(location=[53.26569, -2.87575], zoom_start=12)
folium.map.CustomPane(
    "schools_pane",
    z_index=650
).add_to(m)
schools_fg = folium.FeatureGroup(
    name="All schools",
    show=False,
    pane="schools_pane"
)
primary_fg = folium.FeatureGroup(
    name="Primary schools",
    show=True,
    pane="schools_pane"
)
print("add all LSOA layer")
folium.GeoJson(gdf_wgs, name="All LSOA", show=False,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#267de0",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_10, name="1st decile most deprived", show=True,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#a50026",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_20, name="2nd decile most deprived", show=True,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#d73027",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_30, name="3rd decile most deprived", show=True,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#f46d43",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_40, name="4th decile most deprived", show=False,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#fdae61",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_50, name="5th decile most deprived",
               show=False, tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#fee08b",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_60, name="6th decile most deprived",
               show=False, tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#ffffbf",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_70, name="7th decile most deprived",
               show=False,
                 tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#d9ef8b",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_80, name="8th decile most deprived",
               show=False,
                 tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#a6d96a",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_90, name="9th decile most deprived",
               show=False,
                 tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#66bd63",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_100, name="10th decile most deprived",         
               show=False,
                tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#1a9850",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_wales, name="Welsh IMD data",
               show=False,
                 tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#2f138b",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
folium.GeoJson(imd_england, name="English IMD data", 
                       show=False,
               tooltip=folium.GeoJsonTooltip(
        fields=["LSOA21CD","LSOA21NM", "IMDAbsolute", "IMDDecile"],
        aliases=["LSOA code","LSOA name:", "Overall IMD Rank", "IMD Decile"],
        localize=True,
        sticky=True
    ), style_function=lambda x: {
        "fillColor": "#1ed284",
        "color": "black",
        "weight": 0.5,
        "fillOpacity": 0.3
    }
).add_to(m)
for idx, row in school_wgs.iterrows():
    folium.Marker(
        location=[row.geometry.y, row.geometry.x],
        popup=folium.Popup(
            f"""
            <b>{row['EstablishmentName']}</b><br>
            Pupils: {row['NumberOfPupils']}<br>
            Percent FSM: {row['PercentageFSM']}
            """,
            max_width=300
        )
    ).add_to(schools_fg)
for idx, row in primary_schools_wgs.iterrows():
    folium.Marker(
        location=[row.geometry.y, row.geometry.x],
        popup=folium.Popup(
            f"""
            <b>{row['EstablishmentName']}</b><br>
            Pupils: {row['NumberOfPupils']}<br>
            Percent FSM: {row['PercentageFSM']}
            """,
            max_width=300
        )
    ).add_to(primary_fg)
print("add layer control")
schools_fg.add_to(m)
primary_fg.add_to(m)
folium.LayerControl().add_to(m)
print("save file")
m.save("lsoa_map.html")

