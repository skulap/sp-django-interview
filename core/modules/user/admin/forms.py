from django.contrib.auth.forms import UserCreationForm as BaseUserCreationForm, UserChangeForm as BaseUserChangeForm

from ..models import User


class UserCreationForm(BaseUserCreationForm):
    class Meta(BaseUserCreationForm.Meta):
        model = User
        fields = BaseUserCreationForm.Meta.fields + ('email',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Делаем поле обязательным по умолчанию
        self.fields['email'].required = True

    def clean(self):
        cleaned_data = super().clean()
        # Для обычных пользователей проверяем email
        if not cleaned_data.get('is_superuser', False) and not cleaned_data.get('email'):
            self.add_error('email', 'Это поле обязательно')
        return cleaned_data


class UserChangeForm(BaseUserChangeForm):
    class Meta(BaseUserChangeForm.Meta):
        model = User

    def clean(self):
        cleaned_data = super().clean()
        # Для обычных пользователей проверяем email
        is_superuser = cleaned_data.get('is_superuser', self.instance.is_superuser)
        email = cleaned_data.get('email', self.instance.email)

        if not is_superuser and not email:
            self.add_error('email', 'Это поле обязательно')
        return cleaned_data
