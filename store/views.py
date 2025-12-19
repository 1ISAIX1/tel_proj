from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import TV

def product_list(request):
    query = request.GET.get('q', '')
    tvs = TV.objects.all()
    if query:
        tvs = tvs.filter(name__icontains=query) | tvs.filter(brand__icontains=query)
    context = {'tvs': tvs, 'query': query}
    return render(request, 'store/product_list.html', context)

def product_detail(request, pk):
    tv = get_object_or_404(TV, pk=pk)
    return render(request, 'store/product_detail.html', {'tv': tv})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('store:product_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def profile(request):
    return render(request, 'store/profile.html')
