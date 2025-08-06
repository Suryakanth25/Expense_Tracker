from django.shortcuts import render, redirect
from .forms import ExpenseForm
from .models import Expenses

# Create your views here.
def index(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ExpenseForm()

    expenses = Expenses.objects.order_by('-date')

    return render(request, 'ET/expenses.html', {'form':form, 'expenses':expenses})


def summary(request):
    expenses = Expenses.objects.all()
    total = sum(exp.amount for exp in expenses)
    try:
        with open('summary.txt', 'w') as f:
            f.write(f"Total Expenses': {total}")
            return redirect('index')
    except Exception as e:
        print("Error:", e) 
        return redirect('index') 

