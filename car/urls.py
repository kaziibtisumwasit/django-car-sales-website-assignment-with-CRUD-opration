from django.urls import path
from . import views
urlpatterns = [
    path('add_car/',views.addCar.as_view(),name='addcar'),
    path('edit_car/<int:id>',views.editCar.as_view(),name='editcar'),
    path('delete/<int:id>',views.CarDelete.as_view(),name='delete_car'),
    path('detail/<int:id>',views.carDetail,name='detail'),
    path('buy_car/<int:id>/',views.buy_car,name='buy_car'),
]
