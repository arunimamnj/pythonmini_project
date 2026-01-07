
from django.shortcuts import render, redirect
from .models import Expense

def add_expense(request):
    if request.method == "POST":
        amount = request.POST.get("amount")
        description = request.POST.get("description")
        date = request.POST.get("date")

        Expense.objects.create(
            amount=amount,
            description=description,
            date=date
        )

        return redirect("view")

    return render(request, "add_expense.html")


def expense_list(request):
    expenses = Expense.objects.all()
    return render(request, "expense_list.html", {"expenses": expenses})
def home(request):
    return render(request, "views.html")
