from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm

# 1. READ (List all patients)
def patient_list(request):
    """Fetches all patient records from the database and passes them to the template."""
    patients = Patient.objects.all()
    return render(request, 'patients/patient_list.html', {'patients': patients})

# 2. CREATE (Add a new patient)
def patient_create(request):
    """Handles both displaying the empty form (GET) and saving new patient data (POST)."""
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'patients/patient_form.html', {'form': form})

# 3. UPDATE (Edit an existing patient)
def patient_update(request, pk):
    """Fetches a specific patient by primary key (pk) and updates their record."""
    patient = get_object_or_404(Patient, pk=pk)
    form = PatientForm(request.POST or None, instance=patient)
    if form.is_valid():
        form.save()
        return redirect('patient_list')
    return render(request, 'patients/patient_form.html', {'form': form})

# 4. DELETE (Remove a patient record)
def patient_delete(request, pk):
    """Confirms and deletes a specific patient record from the database."""
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        return redirect('patient_list')
    return render(request, 'patients/patient_confirm_delete.html', {'patient': patient})

def landing_page(request):
    """Displays a welcome landing page and saves the entered ID to the session."""
    if request.method == 'POST':
        staff_id = request.POST.get('staff_id')
        if staff_id:
            # Optionally save their ID in the session to display "Welcome, [ID]" later
            request.session['staff_id'] = staff_id
        return redirect('patient_list')
    return render(request, 'patients/landing.html')