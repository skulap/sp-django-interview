from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.utils.translation import gettext_lazy as _lazy

from .forms import UserCreationForm, UserChangeForm
from ..models import User


class UserAdmin(DefaultUserAdmin):
    add_form = UserCreationForm
    form = UserChangeForm

    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'is_active'
    )
    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )
    list_filter = (
        'is_staff',
        'is_active',
        'is_superuser',
    )
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_lazy('Персональная информация'), {
            'fields': (
                'first_name',
                'last_name',
                'email',
            )
        }),
        (_lazy('Разрешения'), {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions'
            ),
        }),
        (_lazy('Даты'), {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username',
                'password1',
                'password2',
                'email'
            ),
        }),
    )

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['first_name'].validators = User._meta.get_field('first_name').validators
        form.base_fields['last_name'].validators = User._meta.get_field('last_name').validators

        # Динамически меняем обязательность поля
        form = super().get_form(request, obj, **kwargs)
        if not obj or not obj.is_superuser:
            form.base_fields['email'].required = True
        else:
            form.base_fields['email'].required = False

        return form

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('groups')


admin.site.register(User, UserAdmin)
