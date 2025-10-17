from __future__ import annotations

import datetime
import logging
import random
from typing import Any, Dict

from django.db import migrations, models

logger = logging.getLogger(__name__)


def _default_for_field(field: models.Field):
    from django.db import models as dj_models

    if isinstance(field, (dj_models.BooleanField, dj_models.NullBooleanField)):
        return random.choice([True, False])
    if isinstance(field, (dj_models.IntegerField, dj_models.SmallIntegerField,
                          dj_models.BigIntegerField, dj_models.PositiveIntegerField)):
        return 1
    if isinstance(field, (dj_models.FloatField, dj_models.DecimalField)):
        return 1
    if isinstance(field, (dj_models.CharField, dj_models.TextField)):
        try:
            max_len = getattr(field, "max_length", None)
            if max_len and max_len < 10:
                return "d" * max_len
        except Exception:
            pass
        return "default"
    if isinstance(field, dj_models.DurationField):
        return datetime.timedelta(days=30)
    if isinstance(field, dj_models.DateTimeField):
        from django.utils import timezone
        return timezone.now()
    if isinstance(field, dj_models.DateField):
        return datetime.date.today()
    return None


def _create_or_update_instance(model, lookup: Dict[str, Any], defaults: Dict[str, Any] = None):
    defaults = defaults or {}
    obj, created = model.objects.update_or_create(defaults=defaults, **lookup)
    return obj, created


def create_objects(apps, schema_editor):
    """
    Идемпотентная миграция:
    - создаёт/обновляет CityModel и ClubModel с выставленным polymorphic_ctype_id;
    - создаёт 10 MembershipTypeModel с polymorphic_ctype_id;
    - для каждого клуба детерминированно привязывает 5..10 MembershipModel записей,
      при этом у каждой записи также выставляется polymorphic_ctype_id.
    """

    # исторические модели
    CityModel = apps.get_model("spirit_fitness", "CityModel")
    ClubModel = apps.get_model("spirit_fitness", "ClubModel")
    MembershipTypeModel = apps.get_model("spirit_fitness", "MembershipTypeModel")
    MembershipModel = apps.get_model("spirit_fitness", "MembershipModel")

    # ContentType импортируем обычным способом (работает в миграциях)
    from django.contrib.contenttypes.models import ContentType

    # ContentType для каждой исторической модели
    city_ct = ContentType.objects.get_for_model(CityModel)
    club_ct = ContentType.objects.get_for_model(ClubModel)
    mtype_ct = ContentType.objects.get_for_model(MembershipTypeModel)
    membership_ct = ContentType.objects.get_for_model(MembershipModel)

    # 1) Города
    city_titles = ["Москва", "Санкт-Петербург", "Казань", "Уфа", "Воронеж"]
    created_cities = []
    for title in city_titles:
        lookup = {"title": title}
        defaults = {"polymorphic_ctype_id": city_ct.pk}
        city, created = _create_or_update_instance(CityModel, lookup, defaults)
        created_cities.append(city)

    # 2) Клубы — карта
    club_map = {
        "Москва": [
            {"title": "Башня Федерация", "is_open": True, "is_franchise": False},
            {"title": "Метро Беляево", "is_open": True, "is_franchise": False},
            {"title": "Метро Прокшино", "is_open": True, "is_franchise": True},
            {"title": "Метро Войковская", "is_open": True, "is_franchise": False},
            {"title": "Метро Автозаводская", "is_open": False, "is_franchise": False},
        ],
        "Санкт-Петербург": [
            {"title": "Форум", "is_open": False, "is_franchise": False},
            {"title": "Василеостровский", "is_open": True, "is_franchise": False},
            {"title": "Плесецская", "is_open": True, "is_franchise": False},
            {"title": "Невский", "is_open": True, "is_franchise": True},
        ],
        "Казань": [{"title": "Ямашева", "is_open": True, "is_franchise": False}],
        "Уфа": [{"title": "ТЦ Аркада", "is_open": True, "is_franchise": True}],
        "Воронеж": [{"title": "Галерея Чижова", "is_open": False, "is_franchise": False}],
    }

    created_clubs = []
    for city in created_cities:
        for club_data in club_map.get(city.title, []):
            # lookup: title + city
            lookup = {"title": club_data["title"], "city_id": city.pk}
            # defaults: все доступные поля, плюс polymorphic_ctype_id
            defaults = {"polymorphic_ctype_id": club_ct.pk}
            for k, v in club_data.items():
                if k == "title":
                    continue
                try:
                    ClubModel._meta.get_field(k)
                    defaults[k] = v
                except Exception:
                    logger.debug("ClubModel missing field %s — skipping default", k)
            club, created = _create_or_update_instance(ClubModel, lookup, defaults)
            created_clubs.append(club)

    # 3) MembershipType — 10 штук
    membership_type_names = [f"Type {i}" for i in range(1, 11)]
    membership_types = []
    for name in membership_type_names:
        lookup = {"name": name}
        defaults = {"polymorphic_ctype_id": mtype_ct.pk}
        # если есть description field — заполним описание
        try:
            MembershipTypeModel._meta.get_field("description")
            defaults.setdefault("description", f"Описание для {name}")
        except Exception:
            pass
        mt, created = _create_or_update_instance(MembershipTypeModel, lookup, defaults)
        membership_types.append(mt)

    # 4) Membership: для каждого клуба связываем 5..10 типов (детерминированно)
    rnd = random.Random(42)
    membership_objs_count = 0

    for club in created_clubs:
        max_count = min(10, len(membership_types))
        count = rnd.randint(5, max_count)
        chosen_idxs = rnd.sample(range(len(membership_types)), count)

        for i in chosen_idxs:
            mtype = membership_types[i]

            # Попытаемся обнаружить имена FK полей в MembershipModel, указывающие на club и type
            fk_club_field = None
            fk_type_field = None
            for f in MembershipModel._meta.fields:
                related = getattr(f, "related_model", None)
                if related is ClubModel:
                    fk_club_field = f.name
                if related is MembershipTypeModel:
                    fk_type_field = f.name

            # fallback по именам
            if not fk_club_field and any(f.name == "club" for f in MembershipModel._meta.fields):
                fk_club_field = "club"
            if not fk_type_field and any(f.name == "type" for f in MembershipModel._meta.fields):
                fk_type_field = "type"

            fk_club_field = fk_club_field or "club"
            fk_type_field = fk_type_field or "type"

            lookup = {}
            # если поле сохраняет _id явно
            if fk_club_field.endswith("_id"):
                lookup[fk_club_field] = club.pk
            else:
                lookup[fk_club_field] = club

            if fk_type_field.endswith("_id"):
                lookup[fk_type_field] = mtype.pk
            else:
                lookup[fk_type_field] = mtype

            # defaults: polymorphic_ctype_id + попытка заполнить другие обязательные поля
            defaults = {"polymorphic_ctype_id": membership_ct.pk}
            for field in MembershipModel._meta.fields:
                if getattr(field, "auto_created", False) or field.primary_key:
                    continue
                if field.name in lookup or getattr(field, "many_to_many", False):
                    continue
                if field.null or field.has_default():
                    continue
                # пропускаем FK (они в lookup)
                related = getattr(field, "related_model", None)
                if related in (ClubModel, MembershipTypeModel):
                    continue
                val = _default_for_field(field)
                if val is not None:
                    defaults[field.name] = val
                else:
                    logger.warning("Could not determine default for required field %s of MembershipModel", field.name)

            try:
                mm, created = MembershipModel.objects.update_or_create(defaults=defaults, **lookup)
                membership_objs_count += 1
            except Exception as exc:
                logger.exception("Failed to create/update Membership for club=%s type=%s: %s", getattr(club, "pk", club), getattr(mtype, "pk", mtype), exc)

    logger.info("Cities processed: %d", len(created_cities))
    logger.info("Clubs processed: %d", len(created_clubs))
    logger.info("Membership types processed: %d", len(membership_types))
    logger.info("Membership relations attempted: %d", membership_objs_count)


def delete_objects(apps, schema_editor):
    CityModel = apps.get_model("spirit_fitness", "CityModel")
    ClubModel = apps.get_model("spirit_fitness", "ClubModel")
    MembershipTypeModel = apps.get_model("spirit_fitness", "MembershipTypeModel")
    MembershipModel = apps.get_model("spirit_fitness", "MembershipModel")

    # удалить membership связанные с нашими типами
    membership_type_names = [f"Type {i}" for i in range(1, 11)]
    try:
        mts = list(MembershipTypeModel.objects.filter(name__in=membership_type_names))
        if mts:
            # найдём поле, ссылающееся на membership type
            try:
                MembershipModel.objects.filter(**{f"{MembershipModel._meta.get_field('type').name}__in": mts}).delete()
            except Exception:
                # просто удалим все, ссылающиеся на эти типы (если поле называется иначе)
                MembershipModel.objects.filter(type__in=mts).delete()
            MembershipTypeModel.objects.filter(pk__in=[m.pk for m in mts]).delete()
    except Exception:
        logger.exception("Error deleting membership types or membership relations")

    # удалить клубы по нашим титулами
    club_titles = []
    club_map = {
        "Москва": ["Башня Федерация", "Метро Беляево", "Метро Прокшино", "Метро Войковская", "Метро Автозаводская"],
        "Санкт-Петербург": ["Форум", "Василеостровский", "Плесецская", "Невский"],
        "Казань": ["Ямашева"],
        "Уфа": ["ТЦ Аркада"],
        "Воронеж": ["Галерея Чижова"],
    }
    for v in club_map.values():
        club_titles.extend(v)
    try:
        ClubModel.objects.filter(title__in=club_titles).delete()
    except Exception:
        logger.exception("Failed to delete clubs by title")

    # удалить города
    city_titles = ["Москва", "Санкт-Петербург", "Казань", "Уфа", "Воронеж"]
    try:
        CityModel.objects.filter(title__in=city_titles).delete()
    except Exception:
        logger.exception("Failed to delete cities by title")


class Migration(migrations.Migration):

    dependencies = [
        ("spirit_fitness", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_objects, delete_objects),
    ]
