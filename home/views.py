from django.shortcuts import render

def homepage(request):
    context = {
        "nama": "Ryan Andrayadi Kusyanto",
        "title": "Portofolio",
    }
    return render(request, "home_page.html", context)