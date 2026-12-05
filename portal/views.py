from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import HttpResponse, HttpResponseForbidden, HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST
from .forms import PostForm, TicketForm
from .models import News, Post, Ticket

def static_page(request, page):
    # URL configuration supplies fixed trusted filenames only.
    if request.method not in ("GET", "HEAD"):
        return HttpResponseNotAllowed(["GET", "HEAD"])
    return HttpResponse((settings.BASE_DIR / page).read_bytes(), content_type="text/html; charset=utf-8")

def limited(request, action, maximum=12):
    # Single-worker MVP cache. Configure a shared limiter at the proxy before public registration.
    key = "limit:" + action + ":" + request.META.get("REMOTE_ADDR", "unknown")
    if cache.add(key, 1, timeout=60):
        return False
    try:
        return cache.incr(key) > maximum
    except ValueError:
        cache.add(key, 1, timeout=60)
        return False

def too_many():
    return HttpResponse("Too many requests. Try again later.", status=429, headers={"Retry-After":"60"})

@never_cache
@require_http_methods(["GET","POST"])
def account(request):
    form = AuthenticationForm(request)
    register = UserCreationForm()
    if request.method == "POST":
        if request.user.is_authenticated:
            return redirect("account")
        action = request.POST.get("action")
        if action not in ("login","register"):
            return HttpResponseForbidden("Unknown action")
        if limited(request, action):
            return too_many()
        if action == "register":
            if not settings.REGISTRATION_OPEN:
                return HttpResponseForbidden("Registration is closed.")
            register = UserCreationForm(request.POST)
            if register.is_valid():
                user = register.save()
                login(request, user)
                return redirect("account")
        else:
            form = AuthenticationForm(request, data=request.POST)
            if form.is_valid():
                login(request, form.get_user())
                return redirect("account")
    return render(request,"account.html",{"form":form,"register":register,"registration_open":settings.REGISTRATION_OPEN})

@never_cache
@require_POST
def signout(request):
    logout(request)
    return redirect("account")

@never_cache
@require_http_methods(["GET","POST"])
def community(request):
    form = PostForm()
    if request.method == "POST":
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Sign in required.")
        if limited(request, "post", 6):
            return too_many()
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request,"Post submitted for moderation.")
            return redirect("community")
    page = Paginator(Post.objects.filter(approved=True).select_related("author"), 20).get_page(request.GET.get("page"))
    return render(request,"community.html",{"form":form,"page":page})

@never_cache
@require_http_methods(["GET","POST"])
def support(request):
    form = TicketForm()
    if request.method == "POST":
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Sign in required.")
        if limited(request,"ticket",6):
            return too_many()
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.owner = request.user
            ticket.save()
            messages.success(request,"Ticket created.")
            return redirect("support")
    tickets = Ticket.objects.filter(owner=request.user) if request.user.is_authenticated else Ticket.objects.none()
    page = Paginator(tickets,20).get_page(request.GET.get("page"))
    return render(request,"support.html",{"form":form,"page":page})

@require_http_methods(["GET","HEAD"])
def news_index(request):
    return render(request,"news_index.html",{"managed_news":News.objects.filter(published=True)[:50]})

@require_http_methods(["GET","HEAD"])
def news_detail(request, pk):
    return render(request,"news_detail.html",{"entry":get_object_or_404(News,published=True,pk=pk)})
