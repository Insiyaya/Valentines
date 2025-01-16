from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from .models import MenuItem, Order
from .serializers import MenuItemSerializer, OrderSerializer

def is_admin_user(user):
    return user.is_authenticated and user.is_admin

@api_view(['POST'])
def create_user(request):
    data = request.data
    try:
        user = User.objects.create(
            username=data['username'],
            password=data['password'],
            is_superuser=True,
            is_staff=True
        )
        return Response({"message": "User created successfully"}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def login_user(request):
    data = request.data
    user = authenticate(username=data.get('username'), password=data.get('password'))
    if user:
        return Response({"message": "Login successful", "username": user.username}, status=status.HTTP_200_OK)
    else:
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

class ViewAllOrders(APIView):
    def get(self, request):
        if not is_admin_user(request.user):
            return Response({"error": "Access denied"}, status=status.HTTP_403_FORBIDDEN)

        orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

class AddMenuItem(APIView):
    def post(self, request):
        if not is_admin_user(request.user):
            return Response({"error": "Access denied"}, status=status.HTTP_403_FORBIDDEN)

        serializer = MenuItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UpdateMenuItem(APIView):
    def put(self, request, item_id):
        if not is_admin_user(request.user):
            return Response({"error": "Access denied"}, status=status.HTTP_403_FORBIDDEN)

        try:
            menu_item = MenuItem.objects.get(id=item_id)
        except MenuItem.DoesNotExist:
            return Response({"error": "Menu item not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = MenuItemSerializer(menu_item, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DeleteMenuItem(APIView):
    def delete(self, request, item_id):
        if not is_admin_user(request.user):
            return Response({"error": "Access denied"}, status=status.HTTP_403_FORBIDDEN)

        try:
            menu_item = MenuItem.objects.get(id=item_id)
            menu_item.delete()
            return Response({"message": "Menu item deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except MenuItem.DoesNotExist:
            return Response({"error": "Menu item not found"}, status=status.HTTP_404_NOT_FOUND)
