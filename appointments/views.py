from django.shortcuts import render
from .models import Register, Appointment, Doctor, Feedback
from django.contrib import messages
from django.shortcuts import redirect
from datetime import date
from django.db.models import Q
from django.core.mail import send_mail

def home(request):

    feedbacks = Feedback.objects.all().order_by('-id')[:6]

    return render(
        request,
        'appointments/home.html',
        {
            'feedbacks': feedbacks
        }
    )

def login_view(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = Register.objects.filter(
            username=username,
            password=password
        )

        if user:

            request.session['username'] = username

            return redirect('/dashboard/')

        else:

            messages.error(request, "Invalid Username or Password")

    return render(request, 'appointments/login.html')


def register(request):

    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        data = Register(
            username=username,
            email=email,
            password=password
        )

        data.save()

        messages.success(request, "Registration Successful")

    return render(request, 'appointments/register.html')


def appointment(request):

    if 'username' not in request.session:

        return redirect('/login/')

    doctors = Doctor.objects.all()

    if request.method == "POST":

        patient_name = request.POST.get('patient_name')

        doctor_name = request.POST.get('doctor_name')

        appointment_date = request.POST.get('appointment_date')

        appointment_time = request.POST.get('appointment_time')

        doctor = Doctor.objects.get(name=doctor_name)

        if doctor and (
    appointment_time < str(doctor.start_time)
    or
    appointment_time > str(doctor.end_time)
):


            messages.error(
                request,
                f"{doctor.name} is available only between {doctor.start_time} and {doctor.end_time}"
            )

            return redirect('/appointment/')

        data = Appointment(

            username=request.session['username'],

            patient_name=patient_name,

            doctor_name=doctor_name,

            appointment_date=appointment_date,

            appointment_time=appointment_time

        )

        data.save()

        send_mail(

    'Appointment Confirmation',

    f'''
Hello {patient_name},

Your appointment has been booked successfully.

Doctor: {doctor_name}

Date: {appointment_date}

Time: {appointment_time}

Thank you for using Healthcare Platform.
''',

    '23chitranshi@gmail.com',

    ['23chitranshi@gmail.com'],

    fail_silently=False,
)

        messages.success(
            request,
            "Appointment Booked Successfully"
        )

        return redirect('/payment/')

    return render(
        request,
        'appointments/appointment.html',
        {
            'doctors': doctors,
            'today': date.today().isoformat()
        }
    )

def logout_view(request):

    request.session.flush()

    return redirect('/login/')

def dashboard(request):

    if 'username' not in request.session:

        return redirect('/login/')

    username = request.session['username']

    total = Appointment.objects.filter(
        username=username
    ).count()

    pending = Appointment.objects.filter(
        username=username,
        status='Pending'
    ).count()

    confirmed = Appointment.objects.filter(
        username=username,
        status='Confirmed'
    ).count()

    cancelled = Appointment.objects.filter(
        username=username,
        status='Cancelled'
    ).count()

    context = {

        'total': total,

        'pending': pending,

        'confirmed': confirmed,

        'cancelled': cancelled

    }

    return render(
        request,
        'appointments/dashboard.html',
        context
    )


def history(request):

    if 'username' not in request.session:

        return redirect('/login/')

    username = request.session['username']

    search = request.GET.get('search')

    if search:

        data = Appointment.objects.filter(
            username=username,
            patient_name__icontains=search
        )

    else:

        data = Appointment.objects.filter(
            username=username
        )

    doctors = Doctor.objects.all()

    return render(
        request,
        'appointments/history.html',
        {
            'data': data,
            'doctors': doctors
        }
    )

def delete_appointment(request, id):

    data = Appointment.objects.get(id=id)

    data.delete()

    return redirect('/history/')

def edit_appointment(request, id):

    if 'username' not in request.session:

        return redirect('/login/')

    data = Appointment.objects.get(id=id)

    doctors = Doctor.objects.all()

    if request.method == "POST":

        data.patient_name = request.POST.get('patient_name')

        data.doctor_name = request.POST.get('doctor_name')

        data.appointment_date = request.POST.get('appointment_date')

        data.appointment_time = request.POST.get('appointment_time')

        data.save()

        return redirect('/history/')

    return render(
        request,
        'appointments/edit_appointment.html',
        {
            'data': data,
            'doctors': doctors,
            'today': date.today().isoformat()
        }
    )

def print_appointment(request, id):

    if 'username' not in request.session:

        return redirect('/login/')

    data = Appointment.objects.get(id=id)

    return render(
        request,
        'appointments/print.html',
        {'data': data}
    )

def feedback(request):

    if request.method == "POST":

        doctor_name = request.POST.get('doctor_name')

        patient_name = request.POST.get('patient_name')

        rating = request.POST.get('rating')

        message = request.POST.get('message')

        Feedback.objects.create(

            doctor_name=doctor_name,

            patient_name=patient_name,

            rating=rating,

            message=message
        )

        messages.success(
            request,
            "Feedback Submitted Successfully"
        )

        return redirect('/feedback/')

    doctors = Doctor.objects.all()

    return render(
        request,
        'appointments/feedback.html',
        {'doctors': doctors}
    )

def payment(request):

    return render(
        request,
        'appointments/payment.html'
    )