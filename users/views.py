from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Profile, WinPopupStyle

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    popup, created = WinPopupStyle.objects.get_or_create(user=request.user)
    return render(request, 'users/profile.html', {'profile': profile, 'popup': popup})

@login_required
def profile_edit(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    popup, created = WinPopupStyle.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        profile.avatar_url = request.POST.get('avatar_url')
        popup.color = request.POST.get('color')
        popup.message = request.POST.get('message')
        popup.animation = request.POST.get('animation')
        profile.save()
        popup.save()
        return redirect('profile')

    return render(request, 'users/profile_edit.html', {'profile': profile, 'popup': popup})
from django.contrib.auth.forms import UserCreationForm

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('/accounts/login/')
    else:
        form = UserCreationForm()

    return render(request, 'users/signup.html', {'form': form})
