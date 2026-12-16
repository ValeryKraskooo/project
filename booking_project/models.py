from django.db import models

# Create your models here.
class Apartment(models.Model):
    title = models.CharField(max_length=100)
    info = models.TextField()
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', blank=True, null=True)

    
    def __str__(self):
        return self.title
    
class Room(models.Model):
    ROOM_TYPE_CHOICES = {
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Suite', 'Suite'),
        ('Deluxe', 'Deluxe'),
        ('Penthouse', 'Penthouse'),
        ('Studio', 'Studio'),
        ('Family', 'Family'),
        ('Executive', 'Executive'),
        ('Presidential', 'Presidential'),
        ('Cabin', 'Cabin'),
        ('Villa', 'Villa'),
        ('Bungalow', 'Bungalow'),
        ('Loft', 'Loft'),
        ('Cottage', 'Cottage'),
        ('Chalet', 'Chalet'),
    }
    
    name = models.CharField(max_length=100)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    
class Booking(models.Model):
    STATUS_CHOICES = {
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled')
    }
    
    room = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='bookings')
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
   
    def __str__(self):
        return self.room
