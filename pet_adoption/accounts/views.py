# accounts/views.py
from django.contrib.auth import get_user_model
User = get_user_model() 
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from .models import Pet
from django.shortcuts import render, get_object_or_404

# HOME PAGE (normal users)
@login_required(login_url='login')
def home(request):
    return render(request, 'accounts/index.html')

# REGISTER NEW USER 
def register(request):
    if request.method == "POST":
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('userEmail')
        password = request.POST.get('password')
        password2 = request.POST.get('confirmPassword')

        # Validate passwords
        if password != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        # Check if user already exists
        if User.objects.filter(username=email).exists():
            messages.error(request, "An account with this email already exists!")
            return redirect('register')

        # Create user with role
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=firstName,
            last_name=lastName,
            role='adopter'
        )
        user.save()
        
        messages.success(request, f"Account created for {firstName} {lastName}! Please log in.")
        return redirect('login')

    return render(request, 'accounts/userRegistration.html')



# USER LOGIN
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Authenticate user
        user = authenticate(request, username=email, password=password)

        if user:
            login(request, user)

            if user.is_superuser or (hasattr(user, 'role') and user.role == 'admin'):
                messages.success(request, f"Welcome Admin {user.first_name}!")
                return redirect('/admin/')  

            messages.success(request, f"Welcome {user.first_name}!")
            return redirect('home')  
        else:

            messages.error(request, "Invalid email or password")
            return redirect('login')

    return render(request, "accounts/userLogin.html")

# USER LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')

# pets/views.py
def browse_pets(request):
    pets = Pet.objects.filter(status="Available")

    species = request.GET.get("species")
    age = request.GET.get("age")
    state = request.GET.get("state")

    if species:
        pets = pets.filter(species=species)

    if age:
        pets = pets.filter(age=age)

    if state:
        pets = pets.filter(state=state)

    return render(request, "pets/pet_list.html", {"pets": pets})


def pet_detail(request, pk):
    pet = get_object_or_404(Pet, pk=pk)
    return render(request, "pets/pet_detail.html", {"pet": pet})
