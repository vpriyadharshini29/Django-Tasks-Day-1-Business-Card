from django.shortcuts import render

def card(request):
    user = {
        "name": "Priya NSV",
        "role": "Software Developer",
        "email": "priya@example.com",
        "phone": "+91-9876543210"
    }
    return render(request, "card.html", {"user": user})
