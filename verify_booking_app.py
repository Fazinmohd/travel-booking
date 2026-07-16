import os
import django
import json

# Initialize Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_booking.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from destinations.models import Destination
from tours.models import TourPackage
from bookings.models import Booking

def run_tests():
    c = Client()
    print("\n==============================================")
    print("--- AeroVoyage REST API Automated Verification ---")
    print("==============================================\n")
    
    # 1. Test destinations endpoint
    print("1. [GET] /api/destinations/ ...")
    res = c.get('/api/destinations/')
    print(f"   Status: {res.status_code}")
    assert res.status_code == 200
    data = res.json()
    print(f"   Loaded {len(data)} destinations successfully.")
    
    # 2. Test tours endpoint
    print("\n2. [GET] /api/tours/ ...")
    res = c.get('/api/tours/')
    print(f"   Status: {res.status_code}")
    assert res.status_code == 200
    data = res.json()
    print(f"   Loaded {len(data)} tours successfully.")
    
    # 3. Test Register
    print("\n3. [POST] /api/accounts/register/ ...")
    # Delete test_user if it already exists
    User.objects.filter(username='test_user').delete()
    res = c.post('/api/accounts/register/', {
        'username': 'test_user',
        'email': 'test@example.com',
        'password': 'testpassword'
    }, content_type='application/json')
    print(f"   Status: {res.status_code}")
    assert res.status_code == 201
    reg_data = res.json()
    token = reg_data.get('token')
    print(f"   User registered, Token received: {token}")

    # 4. Test Bookings API (Requires auth)
    auth_header = f'Token {token}'
    tour = TourPackage.objects.first()
    print(f"\n4. [POST] /api/bookings/ (Create Booking) ...")
    print(f"   Tour Package Selected: {tour.title} (Price: ${tour.price})")
    print(f"   Number of travelers: 3")
    
    res = c.post('/api/bookings/', {
        'tour_package': tour.id,
        'number_of_travelers': 3
    }, content_type='application/json', HTTP_AUTHORIZATION=auth_header)
    print(f"   Status: {res.status_code}")
    assert res.status_code == 201
    booking_data = res.json()
    booking_id = booking_data.get('id')
    expected_price = float(tour.price) * 3
    actual_price = float(booking_data.get('total_price'))
    print(f"   Booking ID: #{booking_id}")
    print(f"   Booking Total Price: ${actual_price} (Expected: ${expected_price})")
    assert abs(actual_price - expected_price) < 0.01

    # 5. List bookings
    print("\n5. [GET] /api/bookings/ (List User Bookings) ...")
    res = c.get('/api/bookings/', HTTP_AUTHORIZATION=auth_header)
    print(f"   Status: {res.status_code}")
    assert res.status_code == 200
    bookings_list = res.json()
    print(f"   Found {len(bookings_list)} bookings for test_user.")
    assert len(bookings_list) == 1

    # 6. Cancel booking
    print(f"\n6. [POST] /api/bookings/{booking_id}/cancel/ (Cancel Booking) ...")
    res = c.post(f'/api/bookings/{booking_id}/cancel/', HTTP_AUTHORIZATION=auth_header)
    print(f"   Status: {res.status_code}")
    assert res.status_code == 200
    cancel_data = res.json()
    print(f"   Status return: {cancel_data.get('status')}")
    assert cancel_data.get('status') == 'Cancelled'

    # Clean up
    User.objects.filter(username='test_user').delete()
    print("\n==============================================")
    print("--- Verification Successful! Cleanup Done. ---")
    print("==============================================\n")

if __name__ == '__main__':
    run_tests()
