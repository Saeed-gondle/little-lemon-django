# Little Lemon Restaurant API Project

This project is the final capstone for the Meta Back-End Developer Professional Certificate on Coursera. It's a Django application with a REST API for the Little Lemon restaurant, allowing menu management and table bookings.

## Project Structure

The project is composed of two apps:
- `api`: Serves API endpoints of the project
- `restaurant`: Serves the frontend

## Installation

1. Clone this repository
2. Install dependencies:
```bash
pipenv install
# or with pip
pip install -r requirements.txt
```

3. Activate the virtual environment (if using pipenv):
```bash
pipenv shell
```

4. Configure the database settings in `littlelemon/settings.py`
   - The project is configured to use MySQL by default with the following settings:
     ```python
     DATABASES = {
         'default': {
             'ENGINE': 'django.db.backends.mysql',
             'NAME': 'littlelemon_db',
             'USER': 'admin',
             'PASSWORD': 'admin@123!',
             'HOST': '127.0.0.1',
             'PORT': '3306',
             'OPTIONS': {
                 'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"
             }
         }
     }
     ```
   - Before running the project, you need to:
     1. Install MySQL server if not already installed
     2. Create a database named `littlelemon_db`
     3. Create a user with the credentials specified above or update the settings to match your existing MySQL user
   - Alternative: If you prefer to use SQLite (easier for development), uncomment the SQLite configuration in settings.py and comment out the MySQL configuration

5. Install MySQL client (if not using SQLite):
```bash
pip install mysqlclient
```

6. Apply migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

7. Create a superuser:
```bash
python manage.py createsuperuser
```

8. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Menu Items
- `GET /api/menu-items/`: List all menu items
- `POST /api/menu-items/`: Create a new menu item (requires authentication)
- `GET /api/menu-items/{id}/`: Get details of a specific menu item
- `PUT/PATCH /api/menu-items/{id}/`: Update a menu item (requires authentication)
- `DELETE /api/menu-items/{id}/`: Delete a menu item (requires authentication)

### Bookings
- `GET /api/bookings/`: List all bookings (requires authentication)
- `POST /api/bookings/`: Create a new booking (requires authentication)
- `GET /api/bookings/{id}/`: Get details of a specific booking (requires authentication)
- `PUT/PATCH /api/bookings/{id}/`: Update a booking (requires authentication)
- `DELETE /api/bookings/{id}/`: Delete a booking (requires authentication)

### Authentication
- `POST /api/token/login/`: Get JWT token
- `POST /api/token/refresh/`: Refresh JWT token
- `POST /auth/users/`: Register a new user
- User management endpoints provided by Djoser

## Testing

Run the tests with:
```bash
python manage.py test
```

## Technology Stack
- Django
- Django REST Framework
- MySQL
- JWT Authentication (SimpleJWT)
- Djoser 