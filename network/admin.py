from django.contrib import admin
from .models import Node, Edge, RoutePath

admin.site.register(Node)
admin.site.register(Edge)
admin.site.register(RoutePath)
