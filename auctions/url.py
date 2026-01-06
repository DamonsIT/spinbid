from django.urls import path
from . import views

urlpatterns = [
    # Auction pages
    path('', views.auction_list, name='auction_list'),
    path('<int:auction_id>/', views.auction_detail, name='auction_detail'),

    # Live room
    path('live/', views.live_room, name='live_room'),

    # Team board overlay
    path('team-board/', views.team_board, name='team_board'),

    # Assign team (host only)
    path('assign-team/', views.assign_team, name='assign_team'),
]
