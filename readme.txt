Little Lemon Restaurant Web Application

This project contains both a dynamic frontend and a secure REST API backend built using Django, Django REST Framework, Djoser, and MySQL.

=========================================
1. LOCAL HOST FRONTEND WEBSITE
=========================================
- Homepage (Dynamic with Admin Media): http://127.0.0.1:8000/
- About Us: http://127.0.0.1:8000/about/
- Table Booking Form: http://127.0.0.1:8000/book/

=========================================
2. INSOMNIA / POSTMAN REST API TESTING
=========================================
All core data endpoints are protected with Token Authentication. Please follow these steps in Insomnia:

Step 1: Create a User Account
- Endpoint: POST http://127.0.0.1:8000/auth/users/
- JSON Body: {"username": "your_name", "password": "your_secure_password"}

Step 2: Obtain Authorization Token
- Endpoint: POST http://127.0.0.1:8000/auth/token/login/
- JSON Body: {"username": "your_name", "password": "your_secure_password"}
- Copy the "auth_token" from the response.

Step 3: Test Secure API Endpoints (Include Header: 'Authorization: Token <your_token>')
- Menu Items List: GET, POST http://127.0.0.1:8000/api/menu-items/
- Single Menu Item: GET, PUT, DELETE http://127.0.0.1:8000/api/menu-items/<id>/
- Table Bookings API: GET, POST http://127.0.0.1:8000/api/booking/tables/

=========================================
3. RUNNING UNIT TESTS
=========================================
Execute the following command in terminal:
python manage.py test restaurant