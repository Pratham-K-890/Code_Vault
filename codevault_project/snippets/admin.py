from django.contrib import admin
from .models import Snippet,Tag
# Register your models here.

class SnippetAdmin(admin.ModelAdmin):
  list_display=('title','language','owner','created_at','updated_at',)
  search_fields=('title','code',)
  list_filter=('language','owner',)

class TagAdmin(admin.ModelAdmin):
  list_display=('name',)
  list_filter=('name',)  

admin.site.register(Snippet,SnippetAdmin)
admin.site.register(Tag,TagAdmin)