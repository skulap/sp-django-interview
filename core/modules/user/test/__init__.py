from unittest import TestCase

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

from core.modules.user.models import User


class UserModelTestCase(TestCase):
    def setUp(self):
        User.objects.filter(username__startswith="test").delete()

    def test_1_username_case_insensitive(self):
        User.objects.create(username="test_UserX", password="p", email="u1@example.com")
        with self.assertRaises((ValidationError, IntegrityError)):
            User.objects.create(username="test_userx", password="p2", email="u2@example.com")

    def test_2_superuser_without_email_allowed(self):
        admin = User.objects.create_superuser(
            username="test_admin1", password="p", email=None
        )
        self.assertTrue(admin.is_superuser)
        self.assertIn(admin.email, (None, ""))

    def test_3_bulk_create_usernames(self):
        objs = [
            User(username="test_BulkUser", email="a1@example.com"),
            User(username="test_bulkuser", email="a2@example.com"),
        ]
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                User.objects.bulk_create(objs)

    def test_4_normal_user_without_email(self):
        # 4) Обычный пользователь без email -> ошибка (email обязателен для non-superuser)
        with self.assertRaises((ValidationError, IntegrityError)):
            User.objects.create(username="test_NoEmailUser", password="p", email=None)

        with self.assertRaises((ValidationError, IntegrityError)):
            User.objects.create(username="test_NoEmailUser2", password="p", email="")

    def test_5_normal_user_with_invalid_email(self):
        # 5) Некорректный email -> ошибка валидации
        with self.assertRaises((ValidationError, IntegrityError)):
            User.objects.create(
                username="test_BadEmailUser", password="p", email="not-an-email"
            )

    def test_6_two_normal_users_same_email(self):
        User.objects.create(
            username="test_EmailUser1", password="p", email="same@example.com"
        )
        with self.assertRaises((ValidationError, IntegrityError)):
            User.objects.create(
                username="test_EmailUser2", password="p", email="SAME@example.com"
            )

    def test_7_bulk_create_same_email(self):
        # 7) bulk_create двух пользователей с одинаковыми email (регистронезависимо) -> IntegrityError
        objs = [
            User(username="test_bulk_e1", email="dup@example.com"),
            User(username="test_bulk_e2", email="DUP@EXAMPLE.com"),
        ]
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                User.objects.bulk_create(objs)