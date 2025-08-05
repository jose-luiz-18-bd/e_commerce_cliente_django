from django.contrib import admin
from django.urls import path, include

from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.getClientes, name='get_all_clients'),  # localhost:8000/api/
    path('clientes/<int:id>', views.get_by_id, name='get_client'),  # localhost:8000/api/clientes/1
    path('gerenciar_cliente', views.client_manager, name='client_manager'),  # http://127.0.0.1:8000/api/gerenciar_cliente?id=1
]
