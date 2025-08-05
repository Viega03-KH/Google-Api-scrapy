import requests

# Overpass API endpoint
url = "https://overpass-api.de/api/interpreter"

# Toshkent markazi (siz bergan koordinata) va 30 km radiusdagi hotel turlarini so‘raymiz
query = """
[out:json][timeout:25];
(
  node["tourism"="hotel"](around:30000,39.058544, 66.829340);
  way["tourism"="hotel"](around:30000,39.058544, 66.829340);
  relation["tourism"="hotel"](around:30000,39.058544, 66.829340);
);
out center;
"""

print("⏳ Ma'lumotlar olinmoqda...")

# So‘rov yuborish
response = requests.post(url, data={'data': query})

# JSON formatda javobni olish
data = response.json()

# Mehmonxonalarni yig‘ib olish
hotels = []
for el in data.get("elements", []):
    tags = el.get("tags", {})
    hotel = {
        "name": tags.get("name", "Nomaʼlum mehmonxona"),
        "phone": tags.get("phone", "Telefon mavjud emas"),
        "type": tags.get("tourism", "Nomaʼlum")
    }
    hotels.append(hotel)

# Natijalarni chiqarish
if hotels:
    print(f"\n✅ Topilgan mehmonxonalar soni: {len(hotels)}\n")
    for i, hotel in enumerate(hotels, 1):
        print(f"{i}. {hotel['name']}")
        print(f"   📞 Telefon: {hotel['phone']}")
        print(f"   🏨 Turi: {hotel['type']}\n")
else:
    print("❌ Mehmonxonalar topilmadi yoki Overpass API vaqtincha ishlamayapti.")
