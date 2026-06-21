from django.shortcuts import render, redirect
from .models import Profile
from .forms import ProfileForm
import csv
from django.http import HttpResponse

def create_profile(request):
    if request.method == "POST":
        form = ProfileForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('profile_list')
    else:
        form = ProfileForm()
    return render(request,'create_profile.html',{'form': form})

def edit_profile(request, id):
    profile = Profile.objects.get(id=id)

    if request.method == "POST":
        form = ProfileForm(request.POST,instance=profile)

        if form.is_valid():
            form.save()
            return redirect('profile_list')
    else:
        form = ProfileForm(instance=profile)
    return render(request,'edit_profile.html',{'form': form})

def delete_profile(request, id):
    profile = Profile.objects.get(id=id)
    profile.delete()
    return redirect('profile_list')

def profile_list(request):
    profiles = Profile.objects.all()
    return render(request,'profile_list.html',{'profiles': profiles})

def export_profiles(request):
    profiles = Profile.objects.all()
    with open('profiles.csv','w',newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Name', 'Email', 'Age'])

        for profile in profiles:
            writer.writerow([
                profile.id,
                profile.name,
                profile.email,
                profile.age
            ])
    return HttpResponse("Profiles exported successfully.")