"""
=============================================================
  IBM Travel Planner Agent — Sample Data & Destinations
=============================================================
Provides rich sample destination data, travel tips, weather
patterns, and demo trip data for the dashboard and explorer.
"""

FEATURED_DESTINATIONS = [
    {
        "id": "tokyo",
        "name": "Tokyo, Japan",
        "country": "Japan",
        "region": "East Asia",
        "image_url": "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=800",
        "hero_color": "#FF6B6B",
        "description": "A mesmerizing blend of ancient temples, futuristic technology, and world-class cuisine.",
        "highlights": ["Shibuya Crossing", "Mt. Fuji Day Trip", "Senso-ji Temple", "Tsukiji Market", "Akihabara"],
        "best_time": "March–May (Cherry Blossom), Sept–Nov",
        "avg_cost_per_day": 120,
        "currency": "JPY",
        "language": "Japanese",
        "visa_required": True,
        "visa_note": "Visa-free for many nationalities up to 90 days",
        "rating": 4.9,
        "tags": ["culture", "food", "technology", "temples", "nature"],
        "weather": {"spring": "15–22°C", "summer": "25–35°C", "autumn": "15–25°C", "winter": "2–10°C"},
        "travel_tips": [
            "Get a Suica/Pasmo card for seamless transport",
            "Japan Rail Pass is a must for multi-city travel",
            "Book teamLab Borderless/Planets months in advance",
            "Try convenience store food — genuinely excellent",
            "Carry cash — many places don't accept cards"
        ]
    },
    {
        "id": "bali",
        "name": "Bali, Indonesia",
        "country": "Indonesia",
        "region": "Southeast Asia",
        "image_url": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?w=800",
        "hero_color": "#4ECDC4",
        "description": "The Island of Gods — lush rice terraces, spiritual temples, world-class surf and sunsets.",
        "highlights": ["Ubud Rice Terraces", "Uluwatu Temple", "Seminyak Beach", "Mount Batur Sunrise", "Tanah Lot"],
        "best_time": "April–October (Dry Season)",
        "avg_cost_per_day": 45,
        "currency": "IDR",
        "language": "Bahasa Indonesia",
        "visa_required": False,
        "visa_note": "30-day visa on arrival for most nationalities",
        "rating": 4.8,
        "tags": ["beach", "culture", "wellness", "surf", "yoga"],
        "weather": {"spring": "27–32°C", "summer": "26–31°C", "autumn": "25–30°C", "winter": "24–30°C"},
        "travel_tips": [
            "Rent a scooter to explore — it's the local way",
            "Negotiate prices at markets but do so respectfully",
            "Cover shoulders and sarong at temples",
            "Avoid tap water — stick to bottled",
            "Visit rice terraces at sunrise to beat crowds"
        ]
    },
    {
        "id": "paris",
        "name": "Paris, France",
        "country": "France",
        "region": "Europe",
        "image_url": "https://images.unsplash.com/photo-1502602898657-3e91760cbb34?w=800",
        "hero_color": "#A8E6CF",
        "description": "The City of Light — romance, art, haute cuisine, and timeless elegance.",
        "highlights": ["Eiffel Tower", "The Louvre", "Montmartre", "Versailles", "Seine River Cruise"],
        "best_time": "April–June, September–October",
        "avg_cost_per_day": 180,
        "currency": "EUR",
        "language": "French",
        "visa_required": False,
        "visa_note": "Schengen Area — no visa for most Western nationalities",
        "rating": 4.7,
        "tags": ["romance", "art", "history", "food", "fashion"],
        "weather": {"spring": "12–20°C", "summer": "20–30°C", "autumn": "10–18°C", "winter": "2–8°C"},
        "travel_tips": [
            "Book Eiffel Tower and Louvre tickets online in advance",
            "Paris Museum Pass saves money if visiting many museums",
            "Metro is excellent — get a Navigo pass for the week",
            "Many restaurants close 2–7pm (after lunch service)",
            "Basic French phrases go a long way with locals"
        ]
    },
    {
        "id": "newyork",
        "name": "New York City, USA",
        "country": "United States",
        "region": "Americas",
        "image_url": "https://images.unsplash.com/photo-1496442226666-8d4d0e62e6e9?w=800",
        "hero_color": "#FFD93D",
        "description": "The city that never sleeps — boundless energy, culture, food, and iconic skylines.",
        "highlights": ["Central Park", "Times Square", "Brooklyn Bridge", "Met Museum", "High Line"],
        "best_time": "April–June, September–November",
        "avg_cost_per_day": 200,
        "currency": "USD",
        "language": "English",
        "visa_required": True,
        "visa_note": "ESTA for VWP countries, visa required for others",
        "rating": 4.8,
        "tags": ["city", "culture", "food", "entertainment", "shopping"],
        "weather": {"spring": "10–20°C", "summer": "22–32°C", "autumn": "10–20°C", "winter": "-5–5°C"},
        "travel_tips": [
            "Get an OMNY card or MetroCard for subway",
            "NYC Pass or CityPass for major attractions",
            "Walk across Brooklyn Bridge for free + great views",
            "Happy hour and prix-fixe menus save on dining",
            "Street food and delis are fantastic and affordable"
        ]
    },
    {
        "id": "morocco",
        "name": "Marrakech, Morocco",
        "country": "Morocco",
        "region": "Middle East & Africa",
        "image_url": "https://images.unsplash.com/photo-1539020140153-e479b8c22e70?w=800",
        "hero_color": "#FF8B94",
        "description": "A sensory overload of colors, spices, souks, riads, and Saharan sunsets.",
        "highlights": ["Djemaa el-Fna", "Sahara Desert Tour", "Atlas Mountains", "Majorelle Garden", "Medina Souks"],
        "best_time": "March–May, September–November",
        "avg_cost_per_day": 60,
        "currency": "MAD",
        "language": "Arabic, French",
        "visa_required": False,
        "visa_note": "Visa-free for 90 days for many nationalities",
        "rating": 4.6,
        "tags": ["culture", "desert", "architecture", "food", "souks"],
        "weather": {"spring": "18–26°C", "summer": "35–45°C", "autumn": "20–30°C", "winter": "10–18°C"},
        "travel_tips": [
            "Bargaining in souks is expected and part of the culture",
            "Dress modestly, especially in the medina",
            "Book desert tours through your riad for safety",
            "Avoid eating street food if you have a sensitive stomach",
            "Carry small change for tips — it's customary"
        ]
    },
    {
        "id": "newzealand",
        "name": "Queenstown, New Zealand",
        "country": "New Zealand",
        "region": "Oceania",
        "image_url": "https://images.unsplash.com/photo-1507699622108-4be3abd695ad?w=800",
        "hero_color": "#6C5CE7",
        "description": "The adventure capital of the world — bungee jumping, skiing, fjords, and Middle-earth landscapes.",
        "highlights": ["Milford Sound", "Bungee Jumping", "Hobbiton", "Fiordland NP", "Wanaka Lake"],
        "best_time": "December–February (Summer), June–August (Skiing)",
        "avg_cost_per_day": 150,
        "currency": "NZD",
        "language": "English, Māori",
        "visa_required": False,
        "visa_note": "NZeTA required for visa-waiver countries",
        "rating": 4.9,
        "tags": ["adventure", "nature", "skiing", "bungee", "scenic"],
        "weather": {"spring": "10–18°C", "summer": "18–28°C", "autumn": "8–16°C", "winter": "0–8°C"},
        "travel_tips": [
            "Rent a campervan for the ultimate NZ road trip",
            "Book adventure activities early — they fill up fast",
            "Freedom camping rules — always check regulations",
            "DOC hut passes for Great Walks — book months ahead",
            "Fuel is expensive — budget accordingly for road trips"
        ]
    }
]

SAMPLE_ITINERARY = {
    "title": "7-Day Tokyo Adventure",
    "destination": "Tokyo, Japan",
    "duration": 7,
    "budget_total": 1800,
    "budget_per_day": 257,
    "travel_type": "Solo Adventure",
    "days": [
        {
            "day": 1,
            "title": "Arrival & Shinjuku",
            "morning": "Arrive at Narita/Haneda, get Suica card, check in to hotel",
            "afternoon": "Explore Shinjuku — Kabukicho, Golden Gai, Omoide Yokocho",
            "evening": "Tokyo Metropolitan Government Building free observation deck",
            "cost": 80,
            "tips": "Beat jet lag by staying awake until local bedtime"
        },
        {
            "day": 2,
            "title": "Senso-ji & Akihabara",
            "morning": "Senso-ji Temple at sunrise (before crowds), Nakamise Shopping Street",
            "afternoon": "Akihabara — electronics, anime, manga culture",
            "evening": "TeamLab Borderless (book in advance!)",
            "cost": 120,
            "tips": "Senso-ji is most beautiful in early morning mist"
        },
        {
            "day": 3,
            "title": "Mt. Fuji Day Trip",
            "morning": "Shinkansen to Kawaguchiko station (day trip)",
            "afternoon": "Fuji Five Lakes, Chureito Pagoda viewpoint",
            "evening": "Return to Tokyo, dinner in Harajuku",
            "cost": 150,
            "tips": "Check weather forecast — Mt. Fuji is often cloud-covered"
        },
        {
            "day": 4,
            "title": "Shibuya & Harajuku",
            "morning": "Meiji Jingu Shrine, Harajuku's Takeshita Street",
            "afternoon": "Shibuya Crossing, Shibuya Sky observation deck",
            "evening": "Shibuya restaurant row — ramen or yakitori",
            "cost": 100,
            "tips": "Shibuya Sky at sunset is breathtaking"
        },
        {
            "day": 5,
            "title": "Tsukiji & Odaiba",
            "morning": "Tsukiji Outer Market breakfast (best sushi of your life)",
            "afternoon": "Odaiba — teamLab Planets, shopping malls, Gundam statue",
            "evening": "Rainbow Bridge night walk, Tokyo Tower views",
            "cost": 130,
            "tips": "Arrive at Tsukiji by 7am for the freshest options"
        },
        {
            "day": 6,
            "title": "Nikko Day Trip",
            "morning": "JR train to Nikko UNESCO World Heritage Shrines",
            "afternoon": "Tosho-gu Shrine complex, Rinno-ji Temple",
            "evening": "Return to Tokyo, explore Ikebukuro nightlife",
            "cost": 140,
            "tips": "Nikko Pass covers transport and major sites"
        },
        {
            "day": 7,
            "title": "Ginza & Departure",
            "morning": "Ginza luxury shopping, Tsukiji morning visit",
            "afternoon": "Final souvenirs at Don Quijote, head to airport",
            "evening": "Departure",
            "cost": 100,
            "tips": "Allow 3 hours for airport transfer during peak times"
        }
    ]
}

SAMPLE_BUDGET_BREAKDOWN = {
    "trip": "7-Day Tokyo",
    "total": 1800,
    "currency": "USD",
    "categories": [
        {"name": "Flights (Round Trip)", "amount": 600, "percentage": 33, "icon": "✈️"},
        {"name": "Accommodation (7 nights)", "amount": 420, "percentage": 23, "icon": "🏨"},
        {"name": "Food & Dining", "amount": 280, "percentage": 16, "icon": "🍜"},
        {"name": "Transport (Local)", "amount": 120, "percentage": 7, "icon": "🚇"},
        {"name": "Activities & Attractions", "amount": 200, "percentage": 11, "icon": "🎭"},
        {"name": "Shopping & Souvenirs", "amount": 100, "percentage": 6, "icon": "🛍️"},
        {"name": "Miscellaneous", "amount": 80, "percentage": 4, "icon": "💡"},
    ]
}

WEATHER_DATA_MOCK = {
    "tokyo": {"temp": 22, "condition": "Partly Cloudy", "humidity": 65, "wind": "12 km/h", "icon": "⛅"},
    "bali": {"temp": 29, "condition": "Sunny", "humidity": 78, "wind": "8 km/h", "icon": "☀️"},
    "paris": {"temp": 16, "condition": "Light Rain", "humidity": 72, "wind": "15 km/h", "icon": "🌦️"},
    "newyork": {"temp": 18, "condition": "Clear", "humidity": 55, "wind": "20 km/h", "icon": "🌤️"},
    "morocco": {"temp": 28, "condition": "Sunny", "humidity": 30, "wind": "10 km/h", "icon": "☀️"},
    "newzealand": {"temp": 14, "condition": "Overcast", "humidity": 70, "wind": "25 km/h", "icon": "🌥️"},
}

TRAVEL_TIPS_GENERAL = [
    {"category": "Packing", "tip": "Use a packing cube system to maximize luggage space and stay organized."},
    {"category": "Money", "tip": "Notify your bank before travelling to avoid card freezes abroad."},
    {"category": "Health", "tip": "Pack a basic first-aid kit including prescription medications with documentation."},
    {"category": "Digital", "tip": "Download offline maps on Maps.me or Google Maps before leaving WiFi zones."},
    {"category": "Safety", "tip": "Keep digital copies of all documents in a secure cloud folder."},
    {"category": "Budget", "tip": "Eat where locals eat — same quality, often 50% cheaper than tourist areas."},
    {"category": "Culture", "tip": "Learn 5–10 phrases in the local language — it opens doors everywhere."},
    {"category": "Insurance", "tip": "Never skip travel insurance — a single medical emergency can cost thousands."},
]
