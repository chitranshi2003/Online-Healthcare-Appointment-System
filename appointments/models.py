from django.db import models

class Register(models.Model):
    username = models.CharField(max_length=100)

    email = models.EmailField()

    password = models.CharField(max_length=100)

    def __str__(self):
        return self.username
    
class Doctor(models.Model):

    name = models.CharField(max_length=100)

    specialization = models.CharField(max_length=100)

    image = models.URLField(blank=True)

    experience = models.IntegerField(default=1)

    start_time = models.TimeField(null=True)

    end_time = models.TimeField(null=True)

    def __str__(self):

        return self.name
    
class Appointment(models.Model):
    username = models.CharField(max_length=100, null=True)

    patient_name = models.CharField(max_length=100)

    doctor_name = models.CharField(max_length=100)

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return self.patient_name

class Feedback(models.Model):

    doctor_name = models.CharField(max_length=100)

    patient_name = models.CharField(max_length=100)

    rating = models.IntegerField()

    message = models.TextField()

    def __str__(self):

        return self.patient_name
