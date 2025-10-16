from django.shortcuts import render

def dashboard(request):
    context = {
        'total_blood_units': 120,
        'active_donors': 80,
        'pending_requests': 5,
        'expiring_units': 3,
    }
    return render(request, 'dashboard.html', context)
