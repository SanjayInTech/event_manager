from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from events.models import Event
from .forms import ExpenseForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum

@login_required
def expense_list(request, event_id):
    event = get_object_or_404(Event, id=event_id, user=request.user)
    expenses = event.expenses.all()
    total_expenses = expenses.aggregate(Sum('amount'))['amount__sum'] or 0
    remaining = event.budget - total_expenses
    
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.event = event
            expense.save()
            messages.success(request, f"Expense '{expense.category}' added!")
            return redirect('expense_list', event_id=event_id)
    else:
        form = ExpenseForm()
        
    return render(request, 'budget/expense_list.html', {
        'event': event,
        'expenses': expenses,
        'total_expenses': total_expenses,
        'remaining': remaining,
        'form': form
    })
@login_required
def expense_delete(request, event_id, pk):
    event = get_object_or_404(Event, id=event_id, user=request.user)
    expense = get_object_or_404(Expense, pk=pk, event=event)
    if request.method == 'POST' or request.GET.get('confirm') == 'true':
        expense.delete()
        messages.success(request, "Expense deleted successfully.")
    return redirect('expense_list', event_id=event_id)
