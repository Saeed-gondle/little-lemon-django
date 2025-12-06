from django.utils import timezone
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from restaurant.models import Menu, Booking
from .serializers import MenuSerializer, BookingSerializer
from .permissions import IsManagerOrReadOnly

class MenuItemListView(generics.ListCreateAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsManagerOrReadOnly]
    
    def get_queryset(self):
        return Menu.objects.all().order_by('title')

class MenuItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Menu.objects.all()
    serializer_class = MenuSerializer
    permission_classes = [IsManagerOrReadOnly]

class BookingListView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        if self.request.GET.get('date'):
            date = self.request.query_params.get('date')
            return Booking.objects.filter(booking_date=date)
        return Booking.objects.all().order_by('booking_date')

class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated] 