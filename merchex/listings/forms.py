from django import forms
from listings.models import Band, Listing

INPUT_CLASSES = "w-full  px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 mb-5"

class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label= "Nom",
        widget= forms.TextInput(attrs={
            'class': INPUT_CLASSES,'placeholder': 'Nom'
            
        })
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': INPUT_CLASSES
            })
    )
    subject  = forms.CharField(
        max_length=200,
        required=False,
        label='Sujet',
        widget= forms.TextInput(attrs={
            'class': INPUT_CLASSES
        })
    )
    message = forms.CharField(
        min_length=1,
        label= 'Message',
        widget= forms.Textarea(attrs={
            'class': INPUT_CLASSES
        })
    )
    accepter = forms.BooleanField(
        label="J'accepte les conditions", 
        required=True
    )
    
class BandForm(forms.ModelForm):
    class Meta:
        model = Band
        exclude = ('active', 'official_homepage')
        
class ListingForm(forms.ModelForm):
    class Meta:
        model =  Listing
        fields = '__all__'
