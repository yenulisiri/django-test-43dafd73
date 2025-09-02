from django.urls import path
from . import views

urlpatterns = [
    path('calculators/', views.calculator_api_view, name='calculator-list'),
    path('calculators/<int:pk>/', views.calculator_api_view, name='calculator-detail'),
    path('calculators/<int:pk>/<str:operation>/', views.calculate_operation, name='calculator-operation'),
    path('calculators/<int:pk>/reset/', views.reset_calculator, name='calculator-reset'),
]