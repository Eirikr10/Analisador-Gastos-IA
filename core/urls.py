from django.contrib import admin
from django.urls import path
from extratos.views import processar_extrato

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', processar_extrato, name='processar_extrato'),
]