from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User, Group
from rest_framework.test import APIClient
from rest_framework import status
from restaurant.models import Menu, Booking
import datetime

class MenuItemTestCase(TestCase):
    def setUp(self):
        # Create test user and add to Manager group
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword'
        )
        
        # Create Manager group and add user to it
        manager_group = Group.objects.create(name='Manager')
        self.user.groups.add(manager_group)
        
        # Create regular user
        self.regular_user = User.objects.create_user(
            username='regularuser',
            password='testpassword'
        )
        
        # Create test menu items
        Menu.objects.create(title="Test Item 1", price=10.99, inventory=5)
        Menu.objects.create(title="Test Item 2", price=15.99, inventory=10)
    
    def test_get_all_menu_items(self):
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('api:menu-items'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
    
    def test_authenticate_to_create_menu_item(self):
        # Unauthenticated request should fail
        response = self.client.post(
            reverse('api:menu-items'),
            {'title': 'New Item', 'price': '12.99', 'inventory': 5}
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # Authenticated regular user (non-manager) should fail
        self.client.login(username='regularuser', password='testpassword')
        response = self.client.post(
            reverse('api:menu-items'),
            {'title': 'New Item', 'price': '12.99', 'inventory': 5}
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
        # Manager user should succeed
        self.client.login(username='testuser', password='testpassword')
        response = self.client.post(
            reverse('api:menu-items'),
            {'title': 'New Item', 'price': '12.99', 'inventory': 5}
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_menu_item_detail(self):
        menu_item = Menu.objects.first()
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('api:menu-item-detail', kwargs={'pk': menu_item.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], menu_item.title)

class BookingTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword'
        )
        
        # Create test bookings
        today = datetime.date.today()
        Booking.objects.create(name="Test User 1", no_of_guests=4, booking_date=today)
        Booking.objects.create(name="Test User 2", no_of_guests=6, booking_date=today)
    
    def test_authentication_required_for_bookings(self):
        # Unauthenticated request should fail
        response = self.client.get(reverse('api:bookings'))
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        
        # Authenticated request should succeed
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('api:bookings'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    
    def test_get_all_bookings(self):
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('api:bookings'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
    
    def test_create_booking(self):
        self.client.login(username='testuser', password='testpassword')
        response = self.client.post(
            reverse('api:bookings'),
            {
                'name': 'New Booking',
                'no_of_guests': 3,
                'booking_date': datetime.date.today().isoformat()
            }
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
    
    def test_booking_detail(self):
        booking = Booking.objects.first()
        self.client.login(username='testuser', password='testpassword')
        response = self.client.get(reverse('api:booking-detail', kwargs={'pk': booking.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], booking.name) 