from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Event
from .forms import EventForm
from vendors.models import Vendor, Booking
from guests.models import Guest
from django.contrib import messages

@login_required
def event_list(request):
    events = Event.objects.filter(user=request.user)
    return render(request, 'events/event_list.html', {'events': events})

@login_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.user = request.user
            event.save()
            messages.success(request, "Event created successfully!")
            return redirect('event_detail', pk=event.pk)
    else:
        form = EventForm()
    return render(request, 'events/event_form.html', {'form': form})

@login_required
def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk, user=request.user)
    # Smart recommendations: top 5 vendors within budget
    recommended_vendors = Vendor.objects.filter(price__lte=event.budget).order_by('-rating')[:5]
    # Get booked vendors for this event
    bookings = Booking.objects.filter(event=event).select_related('vendor')
    # Get latest guests
    latest_guests = event.guests.all()[:5]
    return render(request, 'events/event_detail.html', {
        'event': event,
        'recommended_vendors': recommended_vendors,
        'bookings': bookings,
        'latest_guests': latest_guests
    })

@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk, user=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, "Event deleted.")
        return redirect('event_list')
    return render(request, 'events/event_confirm_delete.html', {'event': event})
