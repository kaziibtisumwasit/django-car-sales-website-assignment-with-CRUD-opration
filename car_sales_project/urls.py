"""
URL configuration for car_sales_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from .views import home
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home,name='home'),
    path('user/',include('user.urls')),
    path('car/',include('car.urls')),
    path('brand/',include('brand.urls')),
    path('brand/<slug:brand_slug>/',home,name='brand_wise_car'),
]

# settinges er MEDIA_URL ke urlpatterns er shate add korlam ,jate url er through te media ke access korte pari

urlpatterns +=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
## app er moddhe media file rakhle  -->> settings.MEDIA_URL
##globally media file rakhle -->> document_root=settings.MEDIA_ROOT