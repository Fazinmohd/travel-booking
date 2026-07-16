import os
import django
from datetime import date

# Set settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_booking.settings')
django.setup()

from django.contrib.auth.models import User
from destinations.models import Destination
from tours.models import TourPackage

def seed():
    print("Seeding database...")

    # 1. Create superuser if not exists
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'adminpassword')
        print("Created superuser: admin / adminpassword")
    else:
        print("Superuser already exists.")

    # 2. Add Destinations
    dest_data = [
        {
            "name": "Paris",
            "description": "The City of Light, famous for its romantic atmosphere, iconic Eiffel Tower, Louvre Museum, and world-class pastries.",
            "location": "France"
        },
        {
            "name": "Bali",
            "description": "A tropical paradise known for its forested volcanic mountains, iconic rice paddies, beaches, and coral reefs.",
            "location": "Indonesia"
        },
        {
            "name": "Maldives",
            "description": "A tropical nation in the Indian Ocean composed of 26 ring-shaped atolls, boasting pristine beaches and overwater villas.",
            "location": "South Asia"
        },
        {
            "name": "Tokyo",
            "description": "Japan's bustling capital, mixing ultramodern neon skyscrapers with historic temples and Michelin-starred culinary delights.",
            "location": "Japan"
        },
        {
            "name": "Swiss Alps",
            "description": "Breathtaking mountain ranges offering ski resorts, hiking trails, and picturesque lakeside towns like Interlaken.",
            "location": "Switzerland"
        }
    ]

    destinations = {}
    for d in dest_data:
        dest, created = Destination.objects.get_or_create(
            name=d["name"],
            defaults={"description": d["description"], "location": d["location"]}
        )
        destinations[d["name"]] = dest
        if created:
            print(f"Created destination: {d['name']}")

    # 3. Add Tour Packages
    tours_data = [
        {
            "title": "Romantic Paris Getaway",
            "destination_name": "Paris",
            "price": 1290.00,
            "duration_days": 5,
            "start_date": date(2026, 8, 15)
        },
        {
            "title": "Bali Island Temples & Beaches",
            "destination_name": "Bali",
            "price": 850.00,
            "duration_days": 7,
            "start_date": date(2026, 9, 1)
        },
        {
            "title": "Maldives Overwater Luxury Package",
            "destination_name": "Maldives",
            "price": 2490.00,
            "duration_days": 6,
            "start_date": date(2026, 10, 10)
        },
        {
            "title": "Tokyo Culture, Tech & Food Trail",
            "destination_name": "Tokyo",
            "price": 1590.00,
            "duration_days": 8,
            "start_date": date(2026, 9, 20)
        },
        {
            "title": "Swiss Alpine Winter Ski Week",
            "destination_name": "Swiss Alps",
            "price": 1950.00,
            "duration_days": 7,
            "start_date": date(2026, 12, 5)
        }
    ]

    for t in tours_data:
        tour, created = TourPackage.objects.get_or_create(
            title=t["title"],
            defaults={
                "destination": destinations[t["destination_name"]],
                "price": t["price"],
                "duration_days": t["duration_days"],
                "start_date": t["start_date"]
            }
        )
        if created:
            print(f"Created tour package: {t['title']}")

    print("Database seeding completed successfully!")

if __name__ == "__main__":
    seed()
