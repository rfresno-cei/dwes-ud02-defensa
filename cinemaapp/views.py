from django.http import HttpResponse
from django.shortcuts import render

from cinemaapp.forms import MovieForm


# Create your views here.
def form(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('Done')
    else:
        form = MovieForm()
    return render(request, 'cinemaapp/form.html', {'form': form})