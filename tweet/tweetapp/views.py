from django import shortcuts
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Tweet
from .forms import TweetForm, UserRegistrationForm, UserLoginForm


# ============================================================================
# AUTHENTICATION VIEWS
# ============================================================================

@require_http_methods(["GET", "POST"])
def register(request):
    if request.user.is_authenticated:
        return redirect('tweetapp:dashboard')   # changed

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,
                'Registration successful! Please log in with your credentials.'
            )
            return redirect('tweetapp:login')   # changed
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()

    context = {'form': form, 'page_title': 'Register'}
    return render(request, 'auth/register.html', context)


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('tweetapp:dashboard')   # changed

    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('tweetapp:dashboard')   # changed
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()

    context = {'form': form, 'page_title': 'Login'}
    return render(request, 'auth/login.html', context)


@login_required(login_url='tweetapp:login')   # changed
@require_http_methods(["GET", "POST"])
@login_required(login_url='tweetapp:login')
@require_http_methods(["POST"])
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('index')


@login_required(login_url='tweetapp:login')   # changed
def dashboard(request):
    tweets_count = Tweet.objects.filter(user=request.user).count()
    context = {
        'page_title': 'Dashboard',
        'tweets_count': tweets_count,
    }
    return render(request, 'dashboard.html', context)


# ============================================================================
# TWEET VIEWS
# ============================================================================

def index(request):
    return render(request, 'index.html', {'page_title': 'Home'})


def tweet_list(request):
    tweets = Tweet.objects.all().order_by('-created_at')
    context = {
        'tweets': tweets,
        'page_title': 'Tweets'
    }
    return render(request, 'tweet_list.html', context)


@login_required(login_url='tweetapp:login')   # changed
def tweet_create(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            messages.success(request, 'Tweet posted successfully!')
            return redirect('tweetapp:tweet_list')
        else:
            messages.error(request, 'Error creating tweet. Please check the form.')
    else:
        form = TweetForm()

    context = {'form': form, 'page_title': 'Create Tweet'}
    return render(request, 'tweet_form.html', context)


@login_required(login_url='tweetapp:login')   # changed
def tweet_edit(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)

    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tweet updated successfully!')
            return redirect('tweetapp:tweet_list')
        else:
            messages.error(request, 'Error updating tweet. Please check the form.')
    else:
        form = TweetForm(instance=tweet)

    context = {'form': form, 'tweet': tweet, 'page_title': 'Edit Tweet'}
    return render(request, 'tweet_edit_form.html', context)


@login_required(login_url='tweetapp:login')   # changed
def tweet_delete(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id, user=request.user)

    if request.method == 'POST':
        tweet.delete()
        messages.success(request, 'Tweet deleted successfully!')
        return redirect('tweetapp:tweet_list')

    context = {'tweet': tweet, 'page_title': 'Delete Tweet'}
    return render(request, 'tweet_confirm_delete.html', context)