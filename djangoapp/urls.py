from django.urls import path
from djangoapp import views
urlpatterns = [
path('',views.home,name='my_home'),
    path('about/',views.about,name='my_about'),
    path('contact/',views.contact,name='my_contact'),
    path('team/',views.team,name='my_team'),
    path('event/',views.event,name='my_event'),
    path('feature/',views.feature,name='my_feature'),
    path('service/',views.service,name='my_service'),
    path('testimonial/',views.testimonial,name='my_testimonial'),
    path('donation/',views.donation,name='my_donation'),



]