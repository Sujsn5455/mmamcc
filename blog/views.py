

# Create your views here.
from django.shortcuts import render, get_object_or_404
from .models import Post

def blog_list(request):
    blog = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/blog_list.html', {'blog': blog})

def blog_detail(request, slug):
    blog = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/blog_detail.html', {'blog': blog})
