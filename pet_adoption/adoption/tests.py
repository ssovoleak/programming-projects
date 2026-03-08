from django.core.exceptions import ValidationError
from adoption.models import User, Animal, AdoptionApplication
from django.utils import timezone
from django.test import TestCase, Client
from django.urls import reverse

#Model tests
# A test to see that user is created successfully and email uniqueness constraint works
class UserModelTest(TestCase):
    # Tests that a user can be created successfully and default admin flag is False
    def test_create_user(self):
        user = User.objects.create_user(
            username = "testuser",
            email= "user@test.com",
            password= "abc123",
        )
        self.assertEqual(user.email, "user@test.com")
        self.assertFalse(user.is_admin)

    # Tests that the email field must be unique and duplicate emails raise an error
    def test_email_must_be_unique(self):
        User.objects.create_user(
            username= "user1",
            email="user@test.com", 
            password="abc123")
        
        with self.assertRaises(Exception):
            User.objects.create_user(
                username = "user2",
                email="user@test.com", 
                password="xyz456",
                )
# Creates an animal and checks default status and test the __str__ method    
class AnimalModelTest(TestCase):
    def setUp(self):
        self.animal = Animal.objects.create(
            name= "Kitty", 
            species = "cat",
            age= 2, 
            sex = "female",
            breed = "Persian", 
            description = "its a cute cat",
            photo = "animal_photos/images.jpeg",
            suburb = "CBD",
            state = "NSW",
            adoption_fee = 100,
        )
    # Creates an animal and checks default values like status and adoption date
    def test_animal_creation(self):
        self.assertEqual(self.animal.name, "Kitty")
        self.assertEqual(self.animal.status, "Available")
        self.assertIsNone(self.animal.adoption_date)
    
    #Tests the __str__ method of Animal returns the expected format
    def test_animal_str(self):
        self.assertEqual(str(self.animal), "Kitty (Available)")

# Verifies a new adoption application is created with correct defaults and relations
class AdoptionApplicationModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username= "johnny", email="johnny@test.com", password= "abc123"
        )

        self.admin = User.objects.create_user(
            username= "admin", email= "admin@test.com", password= "admin123", is_admin=True,
        )

        self.animal = Animal.objects.create(
            name= "Buddy",
            species= "dog",
            age=3,
            sex="male",
            breed= "Labrador", 
            description = "Friendly dog",
            photo= "animal_photos/buddy.jpg",
            suburb= "Melbourne", 
            state= "VIC",
            adoption_fee= 1500,
        )

        self.application = AdoptionApplication.objects.create(
            animal= self.animal,
            adopter= self.user,
            application_reason= "I love dogs",
        )
    
    # Verifies a new adoption application is created with correct defaults and relations
    def test_application_creation(self):
        self.assertEqual(self.application.decision, "Pending")
        self.assertEqual(self.application.animal, self.animal)
        self.assertEqual(self.application.adopter, self.user)
        self.assertIsNone(self.application.decision_date)
    
    #Tests approving an application updates both the application decision and animal status
    def test_approve_application_logic(self):
        from .views import approve_application 
        result = approve_application(self.application.application_id,self.admin)
        self.application.refresh_from_db()
        self.animal.refresh_from_db()
        self.assertEqual(self.application.decision, "Approved")
        self.assertEqual(self.animal.status, "Adopted")
        self.assertIn("Application approved", result)
    
    #Tests rejecting an application keeps the animal available and updates the decisiom
    def test_reject_application_logic(self):
        from .views import reject_application 
        result = reject_application(self.application.application_id, self.admin)
        self.application.refresh_from_db()
        self.animal.refresh_from_db()
        self.assertEqual(self.application.decision, "Rejected")
        self.assertEqual(self.animal.status, "Available")
        self.assertIn("Application rejected", result)

#View tests 
class AdoptionFormViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username="user1", email="user1@test.com", password="abc123"
        )

        self.animal = Animal.objects.create(
            name="Kitty",
            species="cat",
            age=2,
            sex="female",
            breed="Persian",
            description="Cute cat",
            photo="animal_photos/test.jpg",
            suburb="CBD",
            state="NSW",
            adoption_fee=100,
        )

    #Ensures unauthenticated users are redirected from the adoption form page 
    def test_adoption_form_requires_login(self):
        response = self.client.get(reverse("adoption_form"))
        self.assertEqual(response.status_code, 302)

    #Ensures logged-in users can access the adoption form and that the correct template is used
    def test_adoption_form_loads_for_logged_in_user(self):
        self.client.login(username="user1", password="abc123")
        response = self.client.get(reverse("adoption_form"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "adoption/adoption_form.html")

class AdoptionReviewViewTest(TestCase):
    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="user1", email="user1@test.com", password="abc123"
        )

        self.admin = User.objects.create_user(
            username="admin", email="admin@test.com", password="admin123", is_admin=True
        )

    #Ensures non-admin users are blocked from accessing the review page 
    def test_review_blocks_non_admin(self):
        self.client.login(username="user1", password="abc123")
        response = self.client.get(reverse("adoption_review"))
        self.assertEqual(response.status_code, 302)

    #Ensures admin users can access the review page and correct templates is rendered.
    def test_review_allows_admin(self):
        self.client.login(username="admin", password="admin123")
        response = self.client.get(reverse("adoption_review"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "adoption/adoption_review.html")

#Form tests 
class AdoptionFormTests(TestCase):
    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="user1", email="user1@test.com", password="abc123"
        )

        self.animal = Animal.objects.create(
            name="Buddy",
            species="dog",
            age=3,
            sex="male",
            breed="Lab",
            description="Friendly",
            photo="animal_photos/test.jpg",
            suburb="CBD",
            state="NSW",
            adoption_fee=200,
        )
    # Tests a valid adoption form submission creates an application successfully 
    def test_submit_application_valid(self):
        self.client.login(username="user1", password="abc123")

        response = self.client.post(reverse("submit_application"), {
            "animal_id": self.animal.animal_id,
            "adopt_reason": "Love pets",
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(AdoptionApplication.objects.count(), 1)

    # Tests submitting the form with an empty reason still creates an application and redirects
    def test_submit_application_missing_reason(self):
        self.client.login(username="user1", password="abc123")

        response = self.client.post(reverse("submit_application"), {
            "animal_id": self.animal.animal_id,
            "adopt_reason": "",   # invalid but not None
            })


        self.assertEqual(response.status_code, 302)
        self.assertEqual(AdoptionApplication.objects.count(), 1)

    # Tests unauthenticated users are redirected when attempting to submit the form
    def test_submit_application_not_logged_in(self):
        response = self.client.post(reverse("submit_application"), {
            "animal_id": self.animal.animal_id,
            "adopt_reason": "Test",
        })

        self.assertEqual(response.status_code, 302)

class ReviewFormTests(TestCase):
    def setUp(self):
        self.client = Client()

        self.user = User.objects.create_user(
            username="user1", email="user1@test.com", password="abc123"
        )

        self.admin = User.objects.create_user(
            username="admin", email="admin@test.com", password="admin123", is_admin=True
        )

        self.animal = Animal.objects.create(
            name="Kitty",
            species="cat",
            age=2,
            sex="female",
            breed="Persian",
            description="Cute",
            photo="animal_photos/test.jpg",
            suburb="CBD",
            state="NSW",
            adoption_fee=100,
        )

        self.application = AdoptionApplication.objects.create(
            animal=self.animal,
            adopter=self.user,
            application_reason="Because",
        )

    # tests that an admin can approve an application and update the animal status
    def test_review_valid_approve(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.post(reverse("submit_review"), {
            "application_id": self.application.application_id,
            "decision": "approve",
        })

        self.application.refresh_from_db()
        self.animal.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.application.decision, "Approved")
        self.assertEqual(self.animal.status, "Adopted")

    # Tests submitting a review without a decision still redirects safely 
    def test_review_invalid_missing_decision(self):
        self.client.login(username="admin", password="admin123")

        response = self.client.post(reverse("submit_review"), {
            "application_id": self.application.application_id,
        })

        self.assertEqual(response.status_code, 302)

    #Tests non-admin users cannot submit a review action
    def test_review_blocks_non_admin(self):
        self.client.login(username="user1", password="abc123")

        response = self.client.post(reverse("submit_review"), {
            "application_id": self.application.application_id,
            "decision": "approve",
        })

        self.assertEqual(response.status_code, 302)


