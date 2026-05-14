from django.shortcuts import render, redirect, get_object_or_404
from .models import Guest
from events.models import Event
from .forms import GuestForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt

@login_required
def guest_list(request, event_id):
    event = get_object_or_404(Event, id=event_id, user=request.user)
    guests = event.guests.all()
    if request.method == 'POST':
        form = GuestForm(request.POST)
        if form.is_valid():
            guest = form.save(commit=False)
            guest.event = event
            guest.save()
            messages.success(request, f"Guest {guest.name} added!")
            return redirect('guest_list', event_id=event_id)
    else:
        form = GuestForm()
    return render(request, 'guests/guest_list.html', {
        'event': event,
        'guests': guests,
        'form': form
    })

@login_required
def qr_scanner(request):
    return render(request, 'guests/scanner.html')

@csrf_exempt
@login_required
def mark_attendance(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            qr_data = data.get('qr_data', '')
            # Expecting "guest_id:X,event_id:Y"
            parts = qr_data.split(',')
            guest_id = parts[0].split(':')[1]
            event_id = parts[1].split(':')[1]
            
            guest = get_object_or_404(Guest, id=guest_id, event_id=event_id)
            if guest.event.user != request.user:
                return JsonResponse({'status': 'error', 'message': 'Unauthorized'}, status=403)
            
            guest.attendance_status = True
            guest.save()
            return JsonResponse({'status': 'success', 'message': f'Attendance marked for {guest.name}'})
        except (IndexError, ValueError, KeyError):
            return JsonResponse({'status': 'error', 'message': 'Invalid QR data format'}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)
