
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('programs/', views.programs, name='programs'),
    path('production/', views.production, name='production'),
    path('quality/', views.quality, name='quality'),
    path('supply-chain/', views.supply_chain, name='supply_chain'),
    path('after-sales/', views.after_sales, name='after_sales'),
    path('documents/', views.documents, name='documents'),
    path('analytics/', views.analytics, name='analytics'),
]
