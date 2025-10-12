from django.db import models
from django.core.validators  import MaxValueValidator, MinValueValidator
from datetime import date

class Band(models.Model):
    
    class Genre(models.TextChoices):
        HIP_HOP = 'HH', 'Hip Hop' 
        SYNTH_POP = 'SP', 'Synth Pop'
        ALTERNATIVE_ROCK = 'AR', 'Rock Alternatif'
        
    name = models.fields.CharField(max_length=100,verbose_name="Nom")
    genre = models.fields.CharField(choices=Genre, max_length=5, verbose_name="Genre")
    biography = models.fields.CharField(max_length=1000, verbose_name="Biographie")
    date_formed = models.fields.DateField(validators=[MinValueValidator(date(1900, 1, 1)), MaxValueValidator(date(2021, 1, 1))], verbose_name="Date de création")
    active = models.fields.BooleanField(default= True, verbose_name="Actif")
    official_homepage = models.fields.URLField(null= True, blank= True, verbose_name="Site officiel")
    

    def __str__(self):
        return self.name


class Listing(models.Model):
    
    class Type(models.TextChoices):
        RECORDS = 'RCD','disques',
        CLOTHING = 'CLO', 'vêtements',
        POSTERS = 'PST', 'affiches',
        MISCELLANEOUS = 'MIS', 'divers',
    
    title = models.fields.CharField(max_length=100, verbose_name="Titre")
    description = models.fields.CharField(max_length=700, verbose_name="Description")
    sold = models.BooleanField(default = False, verbose_name="État")
    year = models.IntegerField(null=True, blank=True, verbose_name="Année de production")
    type = models.fields.CharField(choices=Type, max_length=5, verbose_name="Type de produit")
    
    band = models.ForeignKey(Band, null=True, on_delete=models.SET_NULL)
    
    def __str__(self):
        return self.title