from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.contrib import auth
from django.contrib.auth.decorators import login_required



def home(request):
    posts = Post.objects.all().order_by('-id')
    return render(request, 'home.html', {'posts': posts})


@login_required(login_url='/login')
def newpost(request):   
    if request.method == 'POST':
        thoughts = request.POST.get("thoughts")
        image = request.FILES.get("post_img")
        form = Post(user=request.user, thoughts=thoughts, post_image=image)
        form.save()
        return redirect('home')
    
    return render(request, 'newpost.html')


@login_required(login_url='/login')
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)
    else:
        post.likes.add(request.user)

    return redirect('home')


def login(request):
    if request.method == "POST":
        Username = request.POST.get("username")
        Password = request.POST.get("password")

        user = auth.authenticate(username=Username, password=Password)
        auth.login(request, user)
        return redirect('home')
    
    return render(request, 'login.html')


@login_required(login_url='/login')
def logout(request):
    auth.logout(request)
    return redirect('home')