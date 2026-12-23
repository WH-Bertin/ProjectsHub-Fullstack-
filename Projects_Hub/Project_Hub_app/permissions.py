from rest_framework import permissions


#only author my change post 
class IsAuthorOrReadOnly(permissions.BasePermission):
    """any one may read post but only author may change it"""

    def has_object_permission(self,request,view ,obj):
        if request.method in permissions.SAFE_METHODS:
            return True  #GET HEAD and OPTIONS only read 
        return obj.authorName == request.user 