from django.urls import path
from . import views

app_name = 'trabajadores'

urlpatterns = [
    path('', views.index, name='agregar'),
    path('empleados/', views.listar_empleados, name='empleados'),
    path('actualizarEmpleado/<int:id>/', views.editar_empleado, name='editar'),
    path('eliminarEmpleado/<int:id>/', views.eliminar_empleado, name='eliminar'),

    #api urls
    path('api/trabajadores/', views.lista_empleado, name='lista_empleado'),  
    path('api/trabajadores/<int:id>/', views.detalle_empleado, name='detalle_empleado'),
]