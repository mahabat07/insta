from rest_framework.permissions import BasaPermission

class CanViewProfile(BasePermission):
    def has_object_permission(self, request, view, obj):

        if obj == request.user:
            return True

        if not obj.is_private:
            return True

        return obj.followers.filter(id=request.user.id).exists()