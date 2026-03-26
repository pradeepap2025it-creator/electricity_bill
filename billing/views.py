from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.conf import settings
from .bill_calculator import BillCalculator
import datetime

USERNAME = "admin"
PASSWORD = "1234"

def login_view(request):
    if request.method == "POST":
        if request.POST["username"] == USERNAME and request.POST["password"] == PASSWORD:
            request.session["user"] = request.POST["username"]
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})
    return render(request, "login.html")


def home(request):
    if "user" not in request.session:
        return redirect("login")

    if request.method == "POST":
        customer_id = request.POST["customer_id"]
        name = request.POST["name"]
        address = request.POST["address"]
        units = int(request.POST["units"])

        due_date = datetime.datetime.strptime(request.POST["due_date"], "%Y-%m-%d")

        payment_date = None
        if request.POST["payment_date"]:
            payment_date = datetime.datetime.strptime(request.POST["payment_date"], "%Y-%m-%d")

        calc = BillCalculator(units, due_date, payment_date)
        bill = calc.generate_bill(f"{customer_id}, {name}, {address}")

        settings.collection.insert_one(bill)

        return render(request, "bill.html", {"bill": bill})

    return render(request, "index.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")