import requests
import datetime
import pandas as pd
import matplotlib.pyplot as plt
import os
today=datetime.datetime.now()
week_ago=today-datetime.timedelta(days=7)
start_date=week_ago.strftime("%Y-%m-%d")
end_date=today.strftime("%Y-%m-%d")
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response=requests.get(url)
data=response.json()
daily_data=data["daily"]

df=pd.DataFrame({
    "date":pd.to_datetime(daily_data["time"]),
    "max_temp":daily_data["temperature_2m_max"],
    "min_temp": daily_data['temperature_2m_min']
})
df["avg_temp"]=(df["max_temp"]+df["min_temp"])/2
plt.figure(figsize=(6,10))
plt.plot(df["date"],df["max_temp"],'r-o',label='max')
plt.plot(df["date"],df["min_temp"],'b-o',label="min")
plt.plot(df["date"],df["avg_temp"],'g--',label="avg")
plt.title("temperature_of_paris")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

if not os.path.exists("weather"):
    os.makedirs("weather")
plt.savefig('weather/weatherchart.png')
df.to_csv('weather/paris_weather.csv', index=False)
print("Files saved in 'weather' folder")