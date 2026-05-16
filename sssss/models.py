from django.db import models

# Create your models here.
class futbol_dizim(models.Model):
    ati = models.CharField(max_length=100)
    famila = models.CharField(max_length=100)
    jasi = models.IntegerField()
    jili = models.IntegerField()
class ata_anasi (models.Model):
    ati = models.CharField(max_length=100)
    famila = models.CharField(max_length=100)
    jili = models.IntegerField()
    jasi = models.IntegerField()

class ana_maglwmat (models.Model):
     ati = models.CharField(max_length=100)
     famila = models.CharField(max_length=100)
     jili = models.IntegerField()
     jasi = models.IntegerField()
