from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('cliente.urls'), name='clientes_urls'),  # add this line
]
