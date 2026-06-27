from django.shortcuts import render,redirect, get_object_or_404
from .forms import Url
import random
import string
from .models import UrlData

def urlShort(request):
    if request.method == 'POST':
        form = Url(request.POST)
        if form.is_valid():
            slug = ''.join(random.choices(string.ascii_letters, k=10))
            url = form.cleaned_data['url']
            new_url = UrlData(url=url, slug=slug)
            new_url.save()
            return redirect('/')
    else:
        form = Url()

    data = UrlData.objects.all()
    context = {'form': form, 'data': data}
    return render(request, 'index.html', context)


def urlRedirect(request, slugs):
    # Find the original URL by the slug
    data = get_object_or_404(UrlData, slug=slugs)
    return redirect(data.url)  # Redirect to the original URL