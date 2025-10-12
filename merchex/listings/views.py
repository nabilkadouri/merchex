# ~/projects/django-web-app/merchex/listings/views.py

from django.http import HttpResponse
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from .models import Band, Listing
from listings.forms import ContactForm, BandForm, ListingForm


def index(request):
    return render(request, "listings/index.html")

def band_list(request):
    bands = Band.objects.all()
    return render(request, "listings/band_list.html", {"bands": bands})

def band_detail(request, id):
    band = Band.objects.get(id=id)
    return render(request, "listings/band_detail.html", {"band": band})

def band_create(request):
    if request.method == "POST":
        form = BandForm(request.POST)
        if form.is_valid():
            band = form.save()
            return redirect('band-detail',id = band.id)
    else:
        form = BandForm()

    return render(request, "listings/band_create.html", {"form": form})

def band_update(request, id):
    band = Band.objects.get(id=id)
    
    if request.method  == 'POST':
        
        form = BandForm(request.POST, instance=band)
        if form.is_valid():
            form.save()
        return redirect('band-detail', band.id)
    else:
        form =BandForm(instance=band)
        
    return render(request, 'listings/band_update.html', {'form': form})

def band_delete(request, id):
    band  = Band.objects.get(id=id)
    
    if request.method == 'POST':
        band.delete()
        return redirect('band-list')
    
    return render(request, 'listings/band_delete.html', {'band': band})

def about(request):
    return HttpResponse("<h1> À propos<h1> <p>Nous adorons merch !<p>")

def listings(request):
    listings = Listing.objects.all()
    return render(request, "listings/listing.html", {"listings": listings})

def listing_create(request):
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listings')
    else:
        form = ListingForm()
            
    return render(request, 'listings/listing_create.html', {'form': form})
            
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            send_mail(
                subject=f'Message from {form.cleaned_data['name'] or "anonyme"} via Merchex Contact Us form',
                message=form.cleaned_data["message"],
                from_email=form.cleaned_data["email"],
                recipient_list=["admin@merchex.xyz"],
            )

            return render(request, "listings/contact_success.html")
    else:
        form = ContactForm()
    return render(request, "listings/contact.html", {"form": form})
