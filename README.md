# Pet Adoption System

## Installation and Setup Instructions

1. Clone the repository (Branch: adoption-admin)
   git clone <repository-url>
   cd pet_adoption

2. Open a terminal in the project directory (where manage.py is located).

3. Create and activate a virtual environment
   python -m venv venv
   source venv/bin/activate # Mac/Linux
   venv\Scripts\activate # Windows

4. Install required dependencies
   pip install -r requirements.txt

5. Apply migrations
   python manage.py migrate

6. Run the development server
   python manage.py runserver

7. Access the application Open a browser and go to:
   http://127.0.0.1:8000/

## Brief User Guide

Landing Page
The landing page displays the Login page for users to sign in or register. Users can also browse pets without logging in by clicking Browse Pets in the navigation bar.

Landing URL:
http://127.0.0.1:8000/

Main Pages and Their Purpose

• Login / Register Page: Allows users to create an account, log in, and log out.

• Pet Listing Page: Displays all available pets with basic information and images.

• Pet Detail Page: Shows full details about a selected pet and allows users to apply for adoption.

• Adoption Application Page: Users submit an adoption request for a specific pet.

• Admin Dashboard: Admin users can add pets, review adoption applications, approve or reject them, and update pet status.

## User Credentials and Roles

All users created in the database are listed below (passwords shown in plain text for marking purposes
Admin
username: admin
password: admin
Role: Superuser / Admin
Description: Full access to admin panel, manage pets, approve/reject adoption applications.

Normal User
username: Jendelex@gmail.com
password: Thuyduong03!
Description: Normal User Can browse pets and submit adoption applications.

## Test Files List

Test File Locations

- accounts/tests.py
- adoption/tests.py

## How to Run All Tests

Run the following command in the project root: python manage.py test
This will use Django’s test runner to automatically discover and execute all test cases.

## Notes for Markers

- Ensure the virtual environment is activated before running the project.
- Media files are stored in the media/ directory.
- Admin access is required to manage pets and adoption applications.
