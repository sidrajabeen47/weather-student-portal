from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    fees = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

# NEW: Model to log weather data details into MySQL
class WeatherData(models.Model):
    city_name = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    temperature_c = models.DecimalField(max_digits=5, decimal_places=1)
    condition_text = models.CharField(max_length=100)
    condition_icon = models.CharField(max_length=255)
    wind_kph = models.DecimalField(max_digits=6, decimal_places=1)
    humidity = models.IntegerField()
    feelslike_c = models.DecimalField(max_digits=5, decimal_places=1)
    uv_index = models.DecimalField(max_digits=4, decimal_places=1)
    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city_name} - {self.temperature_c}°C"