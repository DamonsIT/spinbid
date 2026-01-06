from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('auction_list'), name='home'),
    path('admin/', admin.site.urls),
    path('auctions/', include('auctions.urls')),
    path('users/', include('users.urls')),
    path('payments/', include('payments.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]
