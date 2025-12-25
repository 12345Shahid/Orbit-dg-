from django.db import models
from django.contrib.auth.models import User

# workspace - jagga 🏢
class Jagga(models.Model):
    naam = models.CharField(max_length=255) # name
    jinish = models.TextField(blank=True) # description
    malik = models.ForeignKey(User, on_delete=models.CASCADE, related_name='amr_jagga') # owner
    shomoy = models.DateTimeField(auto_now_add=True) # created_at

    def __str__(self):
        return self.naam

# board - path 🗺️
class Path(models.Model):
    naam = models.CharField(max_length=255)
    jagga = models.ForeignKey(Jagga, on_delete=models.CASCADE, related_name='paths')
    kakhon = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.naam} in {self.jagga.naam}"

# task - kam ✅
class Kam(models.Model):
    TITLE_BOY = 'low'
    TITLE_MEDIUM = 'medium'
    TITLE_TOP = 'high'
    PRIO_CHOICES = [
        (TITLE_BOY, 'Kom'),
        (TITLE_MEDIUM, 'Majhari'),
        (TITLE_TOP, 'Beshi'),
    ]

    ST_TODO = 'todo'
    ST_DOING = 'doing'
    ST_DONE = 'done'
    ST_CHOICES = [
        (ST_TODO, 'Baki'),
        (ST_DOING, 'Cholche'),
        (ST_DONE, 'Shesh'),
    ]

    matha = models.CharField(max_length=255) # title/head
    bolen = models.TextField(blank=True) # description/content
    poth = models.ForeignKey(Path, on_delete=models.CASCADE, related_name='kams')
    obostha = models.CharField(max_length=20, choices=ST_CHOICES, default=ST_TODO) # status
    gurotto = models.CharField(max_length=20, choices=PRIO_CHOICES, default=TITLE_BOY) # priority
    bondhu = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='nijer_kam') # assigned user
    shomoy_hoyeche = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.matha

# profile - shokol 👤
class Shokol(models.Model):
    manush = models.OneToOneField(User, on_delete=models.CASCADE)
    chhobi = models.ImageField(upload_to='profiles/', blank=True, null=True) # photo
    bio = models.TextField(blank=True)
    digital = models.CharField(max_length=100, blank=True) # phone or something

    def __str__(self):
        return self.manush.username
