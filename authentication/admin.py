# django imports
from django.contrib import admin

# local imports
from . import models

admin.site.register(models.UserProfile)