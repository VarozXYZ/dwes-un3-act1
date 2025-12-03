from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import PermissionRequiredMixin

from freddyapp.forms import AnimatronicForm
from freddyapp.models import Animatronic


# Create your views here.

# Vista de lista - accesible para todos los usuarios (no requiere permisos)
def animatronic_list(request):
    animatronics = Animatronic.objects.all()
    return render(request, 'freddyapp/list.html', {'animatronics': animatronics})

# Vista de creación - requiere permiso add_animatronic
@permission_required('freddyapp.add_animatronic', raise_exception=True)
def animatronic_new(request):
    if request.method == 'POST':
        form = AnimatronicForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('animatronic_list')
    else:
        form = AnimatronicForm()
    return render(request, 'freddyapp/form.html', {'form': form})

# Vista de detalles - requiere que el usuario esté autenticado
@login_required
def animatronic_view(request, id):
    animatronic = get_object_or_404(Animatronic, pk=id)
    return render(request, 'freddyapp/detail.html', {'animatronic': animatronic})

# Vista de actualización - usa PermissionRequiredMixin para verificar permiso change_animatronic
class AnimatronicUpdate(PermissionRequiredMixin, UpdateView):
    permission_required = 'freddyapp.change_animatronic'
    model = Animatronic
    form_class = AnimatronicForm
    template_name = 'freddyapp/form.html'
    success_url = reverse_lazy('animatronic_list')
    pk_url_kwarg = 'id'

# Vista de borrado - usa PermissionRequiredMixin para verificar permiso delete_animatronic
class AnimatronicDelete(PermissionRequiredMixin, DeleteView):
    permission_required = 'freddyapp.delete_animatronic'
    model = Animatronic
    template_name = 'freddyapp/confirm_delete.html'
    success_url = reverse_lazy('animatronic_list')
    pk_url_kwarg = 'id'

# Vista de registro - asigna nuevos usuarios al grupo Client por defecto
def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        # Añade el usuario al grupo Client (que tiene permiso view_animatronic)
        client_group, created = Group.objects.get_or_create(name='Client')
        user.groups.add(client_group)
        return redirect('animatronic_list')
    return render(request, 'freddyapp/form.html', {'form': form})

# Vista de tema - establece la cookie del tema oscuro
def theme(request):
    url_anterior = request.META.get('HTTP_REFERER', '/freddyapp/list')
    resp = redirect(url_anterior)
    resp.set_cookie('theme', 'dark')
    return resp

# Vista de limpiar cookies - elimina la cookie del tema (activa el tema claro)
def clearcookies(request):
    url_anterior = request.META.get('HTTP_REFERER', '/freddyapp/list')
    resp = redirect(url_anterior)
    resp.delete_cookie('theme')
    return resp
