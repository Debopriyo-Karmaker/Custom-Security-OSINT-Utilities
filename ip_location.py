import requests

print("---- IP Location Finder ----")

ip = input("Enter an IP or Domain: ")

url = f"http://ip-api.com/json/{ip}"

response = requests.get(url)
data = response.json()

print("\n--- Result ---")
print("IP:", data["query"])
print("Country:", data["country"])
print("Region:", data["regionName"])
print("City:", data["city"])
print("Timezone:", data["timezone"])
print("ISP:", data["isp"])
print("Latitude:", data["lat"])
print("Longitude:", data["lon"])
