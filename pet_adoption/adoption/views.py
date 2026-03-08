# adoption/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from accounts.models import Pet
from .models import AdoptionApplication


def submit_application(user, animal_id, reason, suburb='', state='', yard_size='', dwelling_type='',
                       home_ownership='', children='', other_pets=''):
    """Create an adoption application with optional home details."""
    animal = get_object_or_404(Pet, id=animal_id)

    if AdoptionApplication.objects.filter(animal=animal, adopter=user).exists():
        return "You have already applied for this pet!"

    reason = reason.strip()
    if not reason:
        return "Please enter a reason for adopting."

    AdoptionApplication.objects.create(
        animal=animal,
        adopter=user,
        application_reason=reason,
        suburb=suburb,
        state=state,
        yard_size=yard_size,
        dwelling_type=dwelling_type,
        home_ownership=home_ownership,
        children=children,
        other_pets=other_pets
    )

    return "Application submitted successfully!"

# User: Adoption form
@login_required
def adoption_form(request):
    pets = Pet.objects.filter(status='Available')
    selected_pet_id = request.GET.get('pet_id')
    selected_pet = pets.filter(id=selected_pet_id).first() if selected_pet_id else None

    return render(request, 'adoption/adoption_form.html', {
        'pets': pets,
        'selected_pet': selected_pet,
    })


# User: Submit adoption application
@login_required
def submit_application_view(request):
    if request.method == 'POST':
        user = request.user
        animal_id = request.POST.get('animal_id')
        reason = request.POST.get('application_reason', '').strip()

        if not reason:
            messages.error(request, "Please enter a reason for adopting.")
            return redirect('adoption_form')

        message = submit_application(
            user=user,
            animal_id=animal_id,
            reason=reason,
            suburb=request.POST.get('suburb', ''),
            state=request.POST.get('state', ''),
            yard_size=request.POST.get('yard_size', ''),
            dwelling_type=request.POST.get('dwelling_type', ''),
            home_ownership=request.POST.get('home_ownership', ''),
            children=request.POST.get('children', ''),
            other_pets=request.POST.get('other_pets', '')
        )

        if "already applied" in message:
            messages.error(request, message)
        else:
            messages.success(request, message)

        return redirect('my_application') 

    return redirect('adoption_form')


# User: My applications
@login_required
def my_application_view(request):
    applications = AdoptionApplication.objects.filter(adopter=request.user)\
                    .select_related('animal')\
                    .order_by('-application_date')
    return render(request, 'adoption/my_application.html', {'applications': applications})

# Admin: Approve application
@login_required
def approve_application(application_id, admin_user):
    application = get_object_or_404(AdoptionApplication, id=application_id)
    application.decision = 'Approved'
    application.reviewer = admin_user
    application.decision_date = timezone.now()
    application.save()

    animal = application.animal
    animal.status = 'Adopted'
    animal.adoption_date = timezone.now()
    animal.save()

    AdoptionApplication.objects.filter(animal=animal).exclude(id=application.id)\
        .update(decision='Rejected', reviewer=admin_user, decision_date=timezone.now())

    return "Application approved successfully."


# Admin: Reject application
@login_required
def reject_application(application_id, admin_user):
    application = get_object_or_404(AdoptionApplication, id=application_id)
    if not getattr(admin_user, 'is_admin', False):
        return "Only admins can reject applications."

    application.decision = 'Rejected'
    application.reviewer = admin_user
    application.decision_date = timezone.now()
    application.save()

    animal = application.animal
    if not AdoptionApplication.objects.filter(animal=animal, decision='Pending').exists():
        animal.status = 'Available'
        animal.save()

    return f"Application for {animal.name} rejected!"

# Admin: View all applications

@login_required
def adoption_review(request):
    user = request.user
    if not getattr(user, 'is_admin', False):
        messages.error(request, "Only admins can access this page.")
        return redirect('adoption_form')

    applications = AdoptionApplication.objects.select_related('animal', 'adopter')\
                    .order_by('-application_date')
    return render(request, 'adoption/adoption_review.html', {'applications': applications})


# Admin: Submit review (approve/reject)
@login_required
def submit_review_view(request):
    if request.method != 'POST':
        return redirect('adoption_review')

    user = request.user
    if not getattr(user, 'is_admin', False):
        messages.error(request, "Only admins can review applications.")
        return redirect('adoption_form')

    application_id = request.POST.get('application_id')
    decision = request.POST.get('decision')

    if not application_id or not decision:
        messages.error(request, "Please select an application and a decision.")
        return redirect('adoption_review')

    if decision == 'approve':
        msg = approve_application(application_id, user)
        messages.success(request, msg)
    elif decision == 'reject':
        msg = reject_application(application_id, user)
        messages.success(request, msg)
    elif decision == 'review':
        messages.info(request, "Application marked for further review.")
    else:
        messages.error(request, "Unknown decision.")

    return redirect('adoption_review')