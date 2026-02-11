from django.shortcuts import render
from django.contrib.auth.models import User
from django.shortcuts import redirect
from .models import Comment, Post
from django.shortcuts import render, get_object_or_404

from .models import Post

def home(request):
    posts = Post.objects.all()
    return render(request, 'index.html', {'posts': posts})


def profile(request, username):
    user = get_object_or_404(User, username=username)
    return render(request, 'profile.html', {'profile_user': user})

def add_comment(request, post_id):
    if request.method == "POST":
        text = request.POST.get('comment')
        post = Post.objects.get(id=post_id)
        Comment.objects.create(
            user=request.user,
            post=post,
            text=text
        )
    return redirect('/')