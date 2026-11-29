from django.contrib import admin

# Register your models here.


from .models import Tag, Dev, Game


admin.site.register(Tag)
admin.site.register(Dev)
admin.site.register(Game)