from django.contrib import admin
from django.urls import path, include
from predictor.views import status

urlpatterns = [
    path('', status, name='root-status'),
    path('admin/', admin.site.urls),
    path('predict/', include('predictor.urls')),
]
