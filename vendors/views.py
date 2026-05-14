from django.shortcuts import render, redirect, get_object_or_404
from .models import Vendor, Booking
from events.models import Event
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import VendorRegistrationForm

def vendor_list(request):
    category = request.GET.get('category')
    max_price = request.GET.get('max_price')
    
    vendors = Vendor.objects.all()
    if category:
        vendors = vendors.filter(category=category)
    if max_price:
        vendors = vendors.filter(price__lte=max_price)
    
    user_events = Event.objects.filter(user=request.user) if request.user.is_authenticated else []
    
    return render(request, 'vendors/vendor_list.html', {
        'vendors': vendors,
        'user_events': user_events,
        'categories': Vendor.CATEGORY_CHOICES
    })

def vendor_register(request):
    if request.method == 'POST':
        form = VendorRegistrationForm(request.POST)
        if form.is_valid():
            vendor = form.save(commit=False)
            vendor.is_approved = False  # New vendors need approval
            vendor.save()
            messages.success(request, "Vendor registered successfully! Waiting for admin approval.")
            return redirect('vendor_list')
    else:
        form = VendorRegistrationForm()
    
    return render(request, 'vendors/vendor_register.html', {'form': form})

@login_required
def book_vendor(request):
    if request.method == 'POST':
        event_id = request.POST.get('event_id')
        vendor_id = request.POST.get('vendor_id')
        event = get_object_or_404(Event, id=event_id, user=request.user)
        vendor = get_object_or_404(Vendor, id=vendor_id)
        
        booking, created = Booking.objects.get_or_create(event=event, vendor=vendor)
        if created:
            from budget.models import Expense
            Expense.objects.create(
                event=event,
                amount=vendor.price,
                category=vendor.get_category_display(),
                date=event.date
            )
            messages.success(request, f"Booked {vendor.name} for {event.name}! Added to expenses.")
        else:
            messages.info(request, f"{vendor.name} is already booked for this event.")
        return redirect('event_detail', pk=event_id)
    return redirect('vendor_list')

@login_required
def unbook_vendor(request):
    if request.method == 'POST':
        booking_id = request.POST.get('booking_id')
        booking = get_object_or_404(Booking, id=booking_id, event__user=request.user)
        event_id = booking.event.id
        vendor_name = booking.vendor.name
        booking.delete()
        messages.success(request, f"Removed {vendor_name} from the event.")
        return redirect('event_detail', pk=event_id)
    return redirect('vendor_list')
