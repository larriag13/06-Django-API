from django.shortcuts import render
from .models import Empleado
# Create your views here.
from . import forms

# def index(request):
#     form = forms.EmpleadoForm()
#     if request.method == 'POST':
#         form = forms.EmpleadoForm(request.POST)
#         if form.is_valid():
#             form.save()
#             #form = forms.EmpleadoForm()  # Reset the form after saving
#             return listar_empleados(request)  # Redirect to the list view after saving
#     data ={form: form}
#     print(data)
#     return render(request, 'apiModel/index.html',data)

def index(request):
    form =forms.EmpleadoForm()
    if request.method=='POST':
        form=forms.EmpleadoForm(request.POST)
        if form.is_valid():
            print("Formulario OK")
            print("Nombre: ",form.cleaned_data['nombre'])
            #ver información procesada desde el form
            form.save()
            return listar_empleados(request)
    data={'form':form}
    return render(request,'apiModel/index.html',data)

def listar_empleados(request):
    empleados = Empleado.objects.all()
    data = {'empleados': empleados}
    return render(request, 'apiModel/empleados.html', data)

def editar_empleado(request, id):
    empleado = Empleado.objects.get(id=id)
    form = forms.EmpleadoForm(instance=empleado)
    if request.method == 'POST':
        form = forms.EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            return listar_empleados(request)  # Redirect to the list view after saving
    data = {'form': form}
    return render(request, 'apiModel/index.html', data)

def eliminar_empleado(request, id):
    empleado = Empleado.objects.get(id=id)
    empleado.delete()
    return listar_empleados(request)  # Redirect to the list view after deleting


from .serializers import EmpleadoSerializer
from .models import Empleado
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def lista_empleado(request):
    if request.method == 'GET':
        empleados = Empleado.objects.all()
        serializer = EmpleadoSerializer(empleados, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = EmpleadoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def detalle_empleado(request, id):
    try:
        empleado = Empleado.objects.get(id=id)
    except Empleado.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = EmpleadoSerializer(empleado)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = EmpleadoSerializer(empleado, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        empleado.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)