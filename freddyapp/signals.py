from django.db.models.signals import post_migrate
from django.dispatch import receiver
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from freddyapp.models import Animatronic


# Signal para crear grupos y permisos después de las migraciones
@receiver(post_migrate)
def create_groups_and_permissions(sender, **kwargs):
    # Solo ejecutar para la app freddyapp
    if sender.name != 'freddyapp':
        return
    
    try:
        # Obtener el ContentType del modelo Animatronic
        content_type = ContentType.objects.get_for_model(Animatronic)
        
        # Obtener todos los permisos para Animatronic (pueden no existir si el modelo aún no está migrado)
        try:
            add_permission = Permission.objects.get(codename='add_animatronic', content_type=content_type)
            change_permission = Permission.objects.get(codename='change_animatronic', content_type=content_type)
            delete_permission = Permission.objects.get(codename='delete_animatronic', content_type=content_type)
            view_permission = Permission.objects.get(codename='view_animatronic', content_type=content_type)
        except Permission.DoesNotExist:
            # Los permisos aún no existen, salir silenciosamente
            return
        
        # Crear grupo Client con permiso view_animatronic
        client_group, created = Group.objects.get_or_create(name='Client')
        if created or view_permission not in client_group.permissions.all():
            client_group.permissions.add(view_permission)
        
        # Crear grupo Staff con todos los permisos
        staff_group, created = Group.objects.get_or_create(name='Staff')
        if created:
            staff_group.permissions.add(add_permission, change_permission, delete_permission, view_permission)
        else:
            # Asegurar que tiene todos los permisos
            for perm in [add_permission, change_permission, delete_permission, view_permission]:
                if perm not in staff_group.permissions.all():
                    staff_group.permissions.add(perm)
    except Exception:
        # Si hay algún error, ignorar (puede ser que el modelo aún no esté listo)
        pass

