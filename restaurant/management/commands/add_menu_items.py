from django.core.management.base import BaseCommand
from restaurant.models import Menu

class Command(BaseCommand):
    help = 'Adds sample menu items to the database'

    def handle(self, *args, **options):
        menu_items = [
            {
                'title': 'Greek Salad',
                'price': 12.99,
                'inventory': 100,
                'description': 'Fresh and crispy Greek salad with cucumber, tomatoes, onions, olives, and feta cheese.'
            },
            {
                'title': 'Bruschetta',
                'price': 8.99,
                'inventory': 80,
                'description': 'Toasted bread with tomatoes, fresh basil, garlic, and olive oil.'
            },
            {
                'title': 'Grilled Fish',
                'price': 24.99,
                'inventory': 50,
                'description': 'Fresh grilled fish of the day with herbs and lemon.'
            },
            {
                'title': 'Pasta Carbonara',
                'price': 16.99,
                'inventory': 65,
                'description': 'Classic Italian pasta with eggs, cheese, pancetta, and black pepper.'
            },
            {
                'title': 'Lemon Dessert',
                'price': 6.99,
                'inventory': 45,
                'description': 'Sweet and tangy lemon dessert to cleanse the palate.'
            }
        ]
        
        for item in menu_items:
            # Check if the item already exists
            if not Menu.objects.filter(title=item['title']).exists():
                Menu.objects.create(
                    title=item['title'],
                    price=item['price'],
                    inventory=item['inventory'],
                    description=item['description']
                )
                self.stdout.write(self.style.SUCCESS(f'Successfully added menu item "{item["title"]}"'))
            else:
                self.stdout.write(self.style.WARNING(f'Menu item "{item["title"]}" already exists'))
        
        self.stdout.write(self.style.SUCCESS('Done adding menu items')) 