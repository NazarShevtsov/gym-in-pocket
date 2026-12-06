from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from user.models import User, UserProfile


# Register your models here.
@admin.register(User)
class CustomUser(UserAdmin):
    pass


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "birth_date", "height", "weight",)
