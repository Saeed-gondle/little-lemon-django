from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core import serializers
from datetime import datetime
from .models import Menu, Booking
from .forms import BookingForm
import json
import os
from django.conf import settings

def home(request):
    """View function for the home page."""
    return render(request, 'index.html')

def about(request):
    """View function for the about page."""
    return render(request, 'restaurant/about.html')

def menu(request):
    """View function for the menu page."""
    menu_items = Menu.objects.all().order_by('title')
    context = {
        'menu_items': menu_items
    }
    return render(request, 'restaurant/menu.html', context)

def menu_item(request, pk):
    """View function for the menu item detail page."""
    menu_item = get_object_or_404(Menu, pk=pk)
    context = {
        'menu_item': menu_item
    }
    return render(request, 'restaurant/menu_item.html', context)

def book(request):
    """View function for the booking page."""
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    
    context = {
        'form': form
    }
    return render(request, 'restaurant/book.html', context)

def bookings(request):
    """View function for the bookings page."""
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(booking_date=date)
    booking_json = serializers.serialize('json', bookings)
    
    context = {
        'bookings': booking_json
    }
    return render(request, 'restaurant/bookings.html', context)

@csrf_exempt
def bookings_api(request):
    """API endpoint for bookings."""
    if request.method == 'POST':
        data = json.loads(request.body)
        exists = Booking.objects.filter(booking_date=data['booking_date']).exists()
        if not exists:
            booking = Booking(
                name=data['name'],
                no_of_guests=data['no_of_guests'],
                booking_date=data['booking_date'],
            )
            booking.save()
        else:
            return HttpResponse("{'error':1}", content_type='application/json')
    
    date = request.GET.get('date', datetime.today().date())
    bookings = Booking.objects.filter(booking_date=date)
    booking_json = serializers.serialize('json', bookings)
    
    return HttpResponse(booking_json, content_type='application/json')

def test_static(request):
    """View function to test static files loading."""
    return render(request, 'restaurant/test_static.html')

def test_images(request):
    """Test view to check if images are accessible and show their paths."""
    static_dir = settings.STATIC_ROOT if settings.STATIC_ROOT else os.path.join(settings.BASE_DIR, 'static')
    img_dir = os.path.join(static_dir, 'restaurant', 'img')
    
    image_files = []
    if os.path.exists(img_dir):
        image_files = os.listdir(img_dir)
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Image Test</title>
        <style>
            body { font-family: Arial, sans-serif; padding: 20px; }
            .img-container { margin-bottom: 20px; border: 1px solid #ddd; padding: 10px; }
            img { max-width: 300px; max-height: 200px; display: block; margin-bottom: 10px; }
            p { margin: 5px 0; }
        </style>
    </head>
    <body>
        <h1>Image Test Page</h1>
        <div>
            <h2>Debug Information:</h2>
            <p>STATIC_URL: {static_url}</p>
            <p>STATIC_ROOT: {static_root}</p>
            <p>MEDIA_URL: {media_url}</p>
            <p>MEDIA_ROOT: {media_root}</p>
            <p>Image directory: {img_dir}</p>
            <p>Images found: {image_count}</p>
        </div>
        <h2>Images in directory:</h2>
        <ul>
    """.format(
        static_url=settings.STATIC_URL,
        static_root=settings.STATIC_ROOT,
        media_url=settings.MEDIA_URL if hasattr(settings, 'MEDIA_URL') else 'Not set',
        media_root=settings.MEDIA_ROOT if hasattr(settings, 'MEDIA_ROOT') else 'Not set',
        img_dir=img_dir,
        image_count=len(image_files)
    )
    
    for img in image_files:
        html += f"<li>{img}</li>"
    
    html += """
        </ul>
        <h2>Direct Image Tests:</h2>
    """
    
    test_images = [
        'logo.png', 
        'logo_footer.png', 
        'greek salad.jpg', 
        'Bruschetta.jpg',
        'lemon dessert.jpg',
        'mario-and-adrian.jpg',
        'restaurant_inside.jpg'
    ]
    
    for img in test_images:
        img_path = f"{settings.STATIC_URL}restaurant/img/{img}"
        html += f"""
        <div class="img-container">
            <h3>{img}</h3>
            <img src="{img_path}" alt="{img}">
            <p>Path: {img_path}</p>
        </div>
        """
    
    html += """
    </body>
    </html>
    """
    
    return HttpResponse(html) 