from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import (
    CountryViewSet, UserProfileListAPIView, UserProfileDetailAPIView, CityViewSet,
    HotelViewSet, RoomListAPIView, RoomDetailAPIView,
    ReviewCreateAPIView, ReviewEditAPIView, BookingViewSet,
    HotelCreateViewSet, RegisterView, LoginView, LogoutView
)

router = SimpleRouter()
router.register(r'countries', CountryViewSet)
router.register(r'cities', CityViewSet)
router.register(r'hotels', HotelViewSet)
router.register(r'bookings', BookingViewSet)
router.register(r'hotel_create', HotelCreateViewSet, basename='hotel-create')

urlpatterns = [
    path('', include(router.urls)),
    path('rooms/', RoomListAPIView.as_view(), name='room_list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('users/', UserProfileListAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('reviews/', ReviewCreateAPIView.as_view(), name='create_review'),
    path('reviews/<int:pk>/', ReviewEditAPIView.as_view(), name='edit_review'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout|')
]


