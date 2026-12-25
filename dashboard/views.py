
from django.shortcuts import render


def home(request):
    return render(request, 'dashboard/index.html')


def programs(request):
    return render(request, 'dashboard/programs.html')


def production(request):
    return render(request, 'dashboard/production.html')


def quality(request):
    return render(request, 'dashboard/quality.html')


def supply_chain(request):
    return render(request, 'dashboard/supply_chain.html')


def after_sales(request):
    return render(request, 'dashboard/after_sales.html')


def documents(request):
    return render(request, 'dashboard/documents.html')


def analytics(request):
    return render(request, 'dashboard/analytics.html')
