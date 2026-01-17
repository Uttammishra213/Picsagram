from django.contrib import admin
from userprofile.models import userProfile, userPost
# Register your models here.

admin.site.register(userProfile)
admin.site.register(userPost)