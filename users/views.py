from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def signup_view(request):
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")

        if User.objects.filter(username=username).exists():
            return JsonResponse({"success": False, "message": "Username already exists"})

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return JsonResponse({"success": True, "message": "Signup successful"})

    return JsonResponse({"error": "Invalid request"}, status=400)


@csrf_exempt
def signin_view(request):
    if request.method == "POST":
        data = json.loads(request.body)
        username = data.get("username")
        password = data.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({"success": True, "message": "Login successful"})
        else:
            return JsonResponse({"success": False, "message": "Invalid credentials"})

    return JsonResponse({"error": "Invalid request"}, status=400)


def logout_view(request):
    logout(request)
    return JsonResponse({"success": True, "message": "Logged out"})
