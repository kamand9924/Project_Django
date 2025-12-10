from django.shortcuts import render

#return home.html
def home(request):
    name = 'kaman'
    return render(request, 'home.html', {'names': name})
