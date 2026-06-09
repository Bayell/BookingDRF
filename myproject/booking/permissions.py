from rest_framework.permissions import BasePermission
from rest_framework.permissions import IsAuthenticated



class CheckRolePermission(BasePermission) :
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.user_role == 'client'


class CreateHotelPermission(BasePermission):
    def has_permission(self, request, view):
        return (
                request.user.is_authenticated and
                request.user.user_role == 'owner'
        )