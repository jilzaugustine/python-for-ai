import requests
def getweather():
    latitude=float(input("enter the latitude"))
    longitude=float(input("enter the longitude"))
    url = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={latitude}"
    f"&longitude={longitude}"
    f"&current=temperature_2m"
    f"&timezone=Asia/Kolkata"
    )
    response=requests.get(url)
    data=response.json()
    return data
print(getweather())
    
   
    
 
    



