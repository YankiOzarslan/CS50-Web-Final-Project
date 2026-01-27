from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.core.paginator import Paginator
import json

from .models import User, Post, Follow, Like

# --- ANA SAYFA (ALL POSTS) ---

def index(request):
    # En yeni postlar en üstte
    allPosts = Post.objects.all().order_by("-id")

    # Sayfa başına 3 post gösterimi
    paginator = Paginator(allPosts, 3)
    page_number = request.GET.get('page')
    posts_of_the_page = paginator.get_page(page_number)

    # Giriş yapmış kullanıcı için beğendiği postların listesi
    whoYouLiked = []
    if request.user.is_authenticated:
        whoYouLiked = Like.objects.filter(user=request.user).values_list('post_id', flat=True)

    return render(request, "network/index.html", {
        "posts_of_the_page": posts_of_the_page,
        "whoYouLiked": list(whoYouLiked)
    })

# --- PROFİL SAYFASI ---

def profile(request, user_id):
    user_profile = User.objects.get(pk=user_id)
    allPosts = Post.objects.filter(user=user_profile).order_by("-id")

    # Takip verileri
    following_list = Follow.objects.filter(user=user_profile)
    followers_list = Follow.objects.filter(user_follower=user_profile)

    # Sayıları alıyoruz (HTML tarafında mavi görünecek olanlar)
    following_count = following_list.count()
    followers_count = followers_list.count()

    isFollowing = False
    if request.user.is_authenticated:
        isFollowing = followers_list.filter(user=request.user).exists()

    # Sayfalama (Profilde 3 post kuralını koruyoruz)
    paginator = Paginator(allPosts, 3)
    page_number = request.GET.get('page')
    posts_of_the_page = paginator.get_page(page_number)

    return render(request, "network/profile.html", {
        "posts_of_the_page": posts_of_the_page,
        "username": user_profile.username,
        "following_count": following_count,
        "followers_count": followers_count,
        "isFollowing": isFollowing,
        "user_profile": user_profile
    })

# --- TAKİP EDİLENLER SAYFASI ---

def following(request):
    if not request.user.is_authenticated:
        return HttpResponseRedirect(reverse("login"))

    # Takip ettiğin kişilerin postlarını verimli bir şekilde filtrele
    following_users = Follow.objects.filter(user=request.user).values_list('user_follower', flat=True)
    followingPosts = Post.objects.filter(user__id__in=following_users).order_by("-id")

    paginator = Paginator(followingPosts, 3)
    page_number = request.GET.get('page')
    posts_of_the_page = paginator.get_page(page_number)

    return render(request, "network/following.html", {
        "posts_of_the_page": posts_of_the_page
    })

# --- POST İŞLEMLERİ (YENİ, EDİT, LİKE) ---

def newPost(request):
    if request.method == "POST" and request.user.is_authenticated:
        content = request.POST.get('content')
        if content:
            Post.objects.create(content=content, user=request.user)
        return HttpResponseRedirect(reverse("index"))
    return HttpResponseRedirect(reverse("index"))

def edit(request, post_id):
    if request.method == "POST":
        data = json.loads(request.body)
        edit_post = Post.objects.get(pk=post_id)
        if edit_post.user == request.user:
            edit_post.content = data["content"]
            edit_post.save()
            return JsonResponse({"message": "Başarılı", "data": data["content"]})
        return JsonResponse({"error": "Yetkisiz"}, status=403)

def add_like(request, post_id):
    if request.user.is_authenticated:
        post = Post.objects.get(pk=post_id)
        Like.objects.get_or_create(user=request.user, post=post)
        return JsonResponse({"message": "Liked"})
    return JsonResponse({"error": "Auth required"}, status=403)

def remove_like(request, post_id):
    if request.user.is_authenticated:
        post = Post.objects.get(pk=post_id)
        Like.objects.filter(user=request.user, post=post).delete()
        return JsonResponse({"message": "Unliked"})
    return JsonResponse({"error": "Auth required"}, status=403)

# --- TAKİP / TAKİPTEN ÇIK ---

def follow(request):
    if request.method == "POST":
        target_user = User.objects.get(username=request.POST['userfollow'])
        Follow.objects.get_or_create(user=request.user, user_follower=target_user)
        return HttpResponseRedirect(reverse("profile", kwargs={'user_id': target_user.id}))

def unfollow(request):
    if request.method == "POST":
        target_user = User.objects.get(username=request.POST['userfollow'])
        Follow.objects.filter(user=request.user, user_follower=target_user).delete()
        return HttpResponseRedirect(reverse("profile", kwargs={'user_id': target_user.id}))

# --- AUTH SİSTEMİ ---

def login_view(request):
    if request.method == "POST":
        u, p = request.POST.get("username"), request.POST.get("password")
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        return render(request, "network/login.html", {"message": "Hatalı giriş."})
    return render(request, "network/login.html")

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))

def register(request):
    if request.method == "POST":
        u, e, p, c = request.POST["username"], request.POST["email"], request.POST["password"], request.POST["confirmation"]
        if p != c:
            return render(request, "network/register.html", {"message": "Şifreler uymuyor."})
        try:
            user = User.objects.create_user(u, e, p)
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        except IntegrityError:
            return render(request, "network/register.html", {"message": "Kullanıcı adı alınmış."})
    return render(request, "network/register.html")
