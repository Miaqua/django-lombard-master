from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CreateReview

@login_required
def review_page(request):
    client = request.user.client_profile
    contracts = client.contracts.filter(status='paid')
    if not contracts.exists():
        return redirect('pages:home')
    if request.method == "POST":
        form = CreateReview(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.client_name = client.full_name
            review.save()
            return redirect('clients:profile')
    else:
        form = CreateReview()

    return render(request, 'reviews/review.html', {'form' : form})

def reviews_list(request):
    return render(request, 'reviews/reviews_list.html')