import requests
from django.shortcuts import render

def user_profile(request):
    url = "https://jsonplaceholder.typicode.com/users/1"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        user = response.json()
        return render(request, "profile_app/profile.html", {"user": user})
    except requests.exceptions.RequestException as e:
        return render(request, "profile_app/profile.html", {"error": str(e)})
