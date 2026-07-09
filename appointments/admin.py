from django.contrib import admin

from .models import Register, Appointment, Doctor

from .models import Feedback


class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'patient_name',
        'doctor_name',
        'appointment_date',
        'appointment_time',
        'status'
    )

    list_editable = ('status',)


admin.site.register(Register)

admin.site.register(Doctor)

admin.site.register(Appointment, AppointmentAdmin)

admin.site.register(Feedback)