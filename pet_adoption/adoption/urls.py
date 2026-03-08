from django.urls import path 
from . import views 


urlpatterns=[
    path('adoption-form/', views.adoption_form, name='adoption_form'), #shows the adoption form to the user
    path('submit-application/', views.submit_application_view, name='submit_application'), #handles the form submission via POST
    path('adoption-review/', views.adoption_review, name='adoption_review'), #shows the admin the list of applications
    path('submit-review/', views.submit_review_view, name='submit_review'),
    path('my-application/', views.my_application_view, name='my_application'),  #handles the decision(approve/reject) via POST.
]