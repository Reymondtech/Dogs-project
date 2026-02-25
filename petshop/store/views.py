from django.shortcuts import render

def home(request):
    return render(request, "store/home.html")

def golden_retriever(request):
    return render(request, "store/pets/golden_retriever.html")

def german_shepherd(request):
    return render(request, "store/pets/german_shepherd.html")

def bulldog(request):
    return render(request, "store/pets/bulldog.html")

def poodle(request):
    return render(request, "store/pets/poodle.html")

def beagle(request):
    return render(request, "store/pets/beagle.html")

def husky(request):
    return render(request, "store/pets/husky.html")
