from django.contrib import admin
from .models import Nodes



@admin.register(Nodes)
class NodesAdmin(admin.ModelAdmin):
    list_display = ("title", "address", "owner", "chat_id", "username",)
    search_fields = ("title", "address", "chat_id", "username")
    