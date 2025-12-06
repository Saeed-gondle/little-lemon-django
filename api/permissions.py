from rest_framework import permissions

class IsManagerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow only managers to create/update/delete menu items.
    Read permissions are allowed to any request.
    """
    
    def has_permission(self, request, view):
        # Allow GET, HEAD, OPTIONS requests
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Check if user is authenticated and is a manager
        return request.user and request.user.is_authenticated and request.user.groups.filter(name='Manager').exists() 