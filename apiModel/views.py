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