from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('bands/', views.band_list, name='band-list'),
    path('bands/<int:id>/', views.band_detail, name= 'band-detail'),
    path('bands/add/', views.band_create, name='band-create'),
    path('bands/<int:id>/change/', views.band_update, name='band-update'),
    path('bands/<int:id>/delete', views.band_delete, name='band-delete'),
    path('about-us/', views.about, name='about_us'),
    path('listings/', views.listings, name='listings'),
    path('listings/add/', views.listing_create, name= 'listing-create'),
    path('contact-us/', views.contact, name='contact'),
]
