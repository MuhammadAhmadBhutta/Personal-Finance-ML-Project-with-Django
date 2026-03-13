from django.urls import path
from .views import home, index, about, predict_credit_score

urlpatterns = [
    path('', home, name='home'),
    path('dashboard/', index, name='index'),
    path('about/', about, name='about'),
    path('predict/', predict_credit_score, name='predict'),
]
