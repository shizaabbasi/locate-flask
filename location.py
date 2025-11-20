from flask import Flask
import folium
app=Flask(__name__)
@app.route("/")
def map_view():
    start=(46.2276,2.2137)
    map_obj=folium.Map(location=start,zoom_start=12)
    folium.Marker(location=start,popup="Paris",tooltip="Click for more INFO").add_to(map_obj)
    map_html=map_obj._repr_html_()
    html=f"""
    <html>
    <head>
    <title>Location Map</title>
    </head>
    <body>
    <h1>Location map app</h1>
    <div>{map_html}</div>
    </body>
    </html>
    """
    return html
if __name__=="__main__":
    app.run(debug=True)