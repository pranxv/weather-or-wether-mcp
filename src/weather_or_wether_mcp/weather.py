import httpx

def check_lat(lat:float) -> float:
	if not -90 <= lat <= 90:
		raise ValueError("Latitude must be between -90 and 90.")
	return lat

def check_lon(lon:float) -> float:
	if not -180 <= lon <= 180:
		raise ValueError("Longitude must be between -180 and 180.")
	return lon

def call_weather_api(lat:float, lon:float) -> dict[str, float|str]:

	response = httpx.get("https://api.open-meteo.com/v1/forecast",
						 params={'latitude': check_lat(lat), 'longitude': check_lon(lon),"current":"temperature_2m"},
						 timeout=5.0,
						 )
	response.raise_for_status()
	data = response.json()
	return {
		"temperature":data["current"]["temperature_2m"],
		"unit":data["current_units"]["temperature_2m"],
		"time":data["current"]["time"],
		"source":"https://open-meteo.com/",
	}
