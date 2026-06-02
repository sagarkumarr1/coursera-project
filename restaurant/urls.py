from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register(r'tables', views.BookingViewSet)

urlpatterns = [
    
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
    path('menu/item/<int:pk>/', views.menu_item_detail, name='menu_item_detail'),

    # Menu endpoints
    path('api/menu-items/', views.MenuItemsView.as_view()),
    path('api/menu-items/<int:pk>', views.SingleMenuItemView.as_view()),
    
    # Booking endpoints 
    path('api/booking/', include(router.urls)),
]