
from django.db import models

class Profile(models.Model):
    naran = models.CharField(max_length=100, default="Memy Sylva")
    titulo = models.CharField(max_length=100, default="Web Developer")
    bio = models.TextField(blank=True)
    foto = models.ImageField(upload_to='images/', blank=True, null=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    fatin = models.CharField(max_length=100, default="Dili, Timor-Leste")
    def __str__(self):
        return self.naran

class About(models.Model):
    titulo = models.CharField(max_length=100, default="About Me")
    deskripsaun = models.TextField()
    def __str__(self):
        return self.titulo

class Education(models.Model):
    eskola = models.CharField(max_length=100)
    kursu = models.CharField(max_length=100)
    tinan = models.CharField(max_length=50)
    deskripsaun = models.TextField(blank=True)
    def __str__(self):
        return f"{self.eskola} - {self.kursu}"

class Skill(models.Model):
    naran = models.CharField(max_length=50)
    nivel = models.CharField(max_length=20, default="★★★★☆")
    emoji = models.CharField(max_length=10, default="PC")
    def __str__(self):
        return self.naran

class Project(models.Model):
    titulo = models.CharField(max_length=100)
    deskripsaun = models.TextField()
    teknologia = models.CharField(max_length=200)
    link = models.URLField(blank=True)
    def __str__(self):
        return self.titulo

class Experience(models.Model):
    servisu = models.CharField(max_length=100)
    kompañia = models.CharField(max_length=100)
    tinan = models.CharField(max_length=50)
    deskripsaun = models.TextField(blank=True)
    def __str__(self):
        return f"{self.servisu} - {self.kompañia}"

class ContactMessage(models.Model):
    naran = models.CharField(max_length=100)
    email = models.EmailField()
    assuntu = models.CharField(max_length=200)
    mensajen = models.TextField()
    data = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.naran} - {self.assuntu}"

class Product(models.Model):
    naran = models.CharField(max_length=100)
    presu = models.DecimalField(max_digits=10, decimal_places=2)
    deskripsaun = models.TextField(blank=True)
    def __str__(self):
        return self.naran


