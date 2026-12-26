from django.contrib import admin
from .models import Medicine, Sale
admin.site.register([Medicine, Sale])
