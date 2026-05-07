from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.db.models.functions import Lower
from django.utils.translation import gettext_lazy as _lazy, gettext as _

_LAST_NAME_PATTERN = (
    r"^"
    r"(?="  # Старт строки и набор lookahead-ов:
    r"(?:[^()]*\([^()]*\))*"  # проверка на сбалансированность круглых скобок (без вложенности)
    r"[^()]*$)"
    r"(?!.*(?:[.\-',()]{2}))"  # Запрещаем любые 2 подряд символа из набора: .  -  '  ,  (  )
    r"(?!.* {2})"  # Запрещаем два пробела подряд
    r"(?![.\-',\) ])"  # Первый символ не может быть: .  -  '  ,  пробел или )
    r"[A-Za-zА-Яа-яЁё.\-',() ]+"  # Допустимые символы (один или более)
    r"(?<![.\-',\( ])"  # Последний символ не может быть: .  -  '  ,  пробел или (
    r"$"
)
_FIRST_NAME_PATTERN = (
    r"^"
    r"(?="  # Старт строки с проверкой балансировки скобок:
    r"(?:[^()]*\([^()]*\))*"  # круглых скобок (без вложенности)
    r"[^()]*$)"
    r"(?!.*(?:[.\-',()]{2}))"  # Запрещаем любые 2 подряд символа из набора: .  -  '  ,  (  )
    r"(?!.* {2})"  # Запрещаем два пробела подряд
    r"(?![.\-',\) ])"  # Первый символ не может быть: .  -  '  ,  пробел или )
    r"[A-Za-zА-Яа-яЁё.\-',() ]+"  # Допустимые символы (один или более)
    r"(?<![-',\( ])"  # Последний символ не может быть: -  '  ,  пробел или (
    r"$"
)


class User(AbstractUser):
    """
    Основная модель пользователя
    """

    class Meta:
        verbose_name = _lazy("Пользователь")
        verbose_name_plural = _lazy("Пользователи")

        # Здесь проверка на уровне БД
        constraints = [
            # Уникальность username независимо от регистра
            models.UniqueConstraint(
                Lower("username", output_field=models.CharField()),
                name="username_unique_case_insensitive",
            ),
            # Уникальность email независимо от регистра, если заполнен
            models.UniqueConstraint(
                Lower("email", output_field=models.CharField()),
                name="email_unique_when_not_null_and_case_insensitive",
                condition=models.Q(email__isnull=False) & ~models.Q(email=""),
            ),
            # Требовать email, если не is_superuser
            models.CheckConstraint(
                check=(
                    models.Q(is_superuser=True)
                    | (~models.Q(email__isnull=True) & ~models.Q(email=""))
                ),
                name="email_required_for_non_superuser",
            ),
        ]


    first_name = models.CharField(
        verbose_name=_lazy("Имя"),
        max_length=150,
        blank=True,
        null=True,
        validators=[RegexValidator(regex=_FIRST_NAME_PATTERN)],
    )
    last_name = models.CharField(
        verbose_name=_lazy("Фамилия"),
        max_length=150,
        blank=True,
        null=True,
        validators=[RegexValidator(regex=_LAST_NAME_PATTERN)],
    )

    email = models.EmailField(verbose_name=_lazy("E-mail адрес"), blank=True, null=True)

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "username"

    REQUIRED_FIELDS = []

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def _check_required_fields_for_not_superuser(self):
        REQUIRED_FIELDS = ["email"]

        if not self.is_superuser:
            for field in REQUIRED_FIELDS:
                field_val = getattr(self, field, None)
                if field_val is None or field_val == "":
                    raise ValidationError({field: _("Это поле не может быть пустым")})

    def clean(self):
        super(User, self).clean()

        self._check_required_fields_for_not_superuser()

    def save(self, *args, **kwargs):
        self.full_clean()
        return super(User, self).save(*args, **kwargs)


    # TODO:
    #  1. Поле username должно быть всегда уникальным, независимо от регистра (считаем что usernames "user_x" и "user_X" равны).
    #  2. Поле email должно быть обязательным для пользователей, которые не являются администраторами (is_superuser = False).
    #  При этом, поле email должно быть уникальным и уникальность не должна зависеть от регистра.
    #  Невалидные email адреса не должны пропускаться.
    #
    #  Ограничения должны работать и при bulk операциях (кроме валидности email. Т.е. при bulk операциях допускаются невалидные email адреса)

