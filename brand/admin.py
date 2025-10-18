from django.contrib import admin

# Register your models here.
from .models import Brand


# admin.site.register(Brand)

class BrandAdmin(admin.ModelAdmin):# for castomizing admin pannel
    prepopulated_fields = {'slug' : ('brand_name',)}
    list_display =['brand_name' , 'slug']

admin.site.register(Brand,BrandAdmin)