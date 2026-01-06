from django.urls import path
from . import views

urlpatterns = [
    path('assign-team/', views.assign_team, name='assign_team'),
    path('live/', views.live_room, name='live_room'),
    path('', views.auction_list, name='auction_list'),
    path('<int:item_id>/', views.auction_detail, name='auction_detail'),
    path('<int:item_id>/bid/', views.place_bid, name='place_bid'),
]
