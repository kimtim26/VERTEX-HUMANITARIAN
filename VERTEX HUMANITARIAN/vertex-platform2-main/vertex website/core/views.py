from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def expertise(request):
    return render(request, "expertise.html")


def capabilities(request):
    return render(request, "capabilities.html")


def research(request):
    return render(request, "research.html")


def where_we_work(request):
    return render(request, "where-we-work.html")


def people(request):
    return render(request, "people.html")


def contact(request):
    return render(request, "contact.html")


def placeholder(request, page_title):
    return render(request, "placeholder.html", {"page_title": page_title})