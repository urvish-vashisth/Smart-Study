from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from accounts.forms import SignUpForm, LoginForm
from django.http import JsonResponse

def signup_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            if form.is_valid():
                user = form.save()
                login(request, user)
                return JsonResponse({"success": True})
            else:
                # send errors as plain text for modal
                errors = form.errors.get_json_data()
                error_messages = [v[0]["message"] for k, v in errors.items()]
                return JsonResponse({"success": False, "error": " | ".join(error_messages)})
        else:
            if form.is_valid():
                user = form.save()
                login(request, user)
                return redirect("home")
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            if form.is_valid():
                user = form.get_user()
                login(request, user)
                return JsonResponse({"success": True})
            else:
                # detailed error for modal
                return JsonResponse({"success": False, "error": "Invalid username or password"})
        else:
            if form.is_valid():
                user = form.get_user()
                login(request, user)
                return redirect("home")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("home")
