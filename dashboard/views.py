from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from events.models import Event
from budget.models import Expense
from guests.models import Guest
from django.db.models import Sum

@login_required
def dashboard_view(request):
    events = Event.objects.filter(user=request.user)
    
    # Global stats
    total_events = events.count()
    total_budget = events.aggregate(Sum('budget'))['budget__sum'] or 0
    total_expenses = Expense.objects.filter(event__user=request.user).aggregate(Sum('amount'))['amount__sum'] or 0
    
    # Data for charts (using the most recent event)
    latest_event = events.order_by('-created_at').first()
    
    context = {
        'total_events': total_events,
        'total_budget': total_budget,
        'total_expenses': total_expenses,
        'latest_event': latest_event,
    }
    
    if latest_event:
        # Pie chart: Expense Breakdown
        expense_breakdown = latest_event.expenses.values('category').annotate(total=Sum('amount'))
        context['expense_categories'] = [e['category'] for e in expense_breakdown]
        context['expense_values'] = [float(e['total']) for e in expense_breakdown]
        
        # Attendance Stats: [Attended, Not Attended]
        total_guests = latest_event.guests.count()
        attended_guests = latest_event.guests.filter(attendance_status=True).count()
        context['attendance_data'] = [attended_guests, max(0, total_guests - attended_guests)]
        
    return render(request, 'dashboard/dashboard.html', context)
