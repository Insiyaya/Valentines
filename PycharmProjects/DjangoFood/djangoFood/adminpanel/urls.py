from django.urls import path
from .views import create_user,login_user, ViewAllOrders, AddMenuItem, UpdateMenuItem, DeleteMenuItem


urlpatterns = [
    path('auth/create-user', create_user, name='create_user'),
    path('auth/login', login_user, name='login_user'),
    path('admin/orders', ViewAllOrders.as_view(), name='view_all_orders'),
    path('admin/menu', AddMenuItem.as_view(), name='add_menu_item'),
    path('admin/menu/<int:item_id>', UpdateMenuItem.as_view(), name='update_menu_item'),
    path('admin/menu/<int:item_id>', DeleteMenuItem.as_view(), name='delete_menu_item'),
]

