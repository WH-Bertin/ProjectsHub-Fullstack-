from rest_framework import permissions,viewset 
from rest_framework.decorators import api_view,permission_classes
from drf_spectacular.utils import extend_schema 
from rest_framework.response import Response 
from .permissions import IsAuthorOrReadOnly
from .serializers import F_projectsSerializer,MeSerializer
from .models import F_projects


class F_projectsViewSet(viewset.ModelViewSet):
    """list, create, retrieve, update, partial_update, destroy"""
    serializer_class = F_projectsSerializer 
    permission_classes =[
        permissions.IsAuthenticatedOrReadOnly ,# writing needs login
        IsAuthorOrReadOnly,# changing needs author 
    ]

    def get_queryset(self):
        posts = F_projects.objects.select_related("authorName")
        authorName = self.request.query_params.get("authorName")
        if authorName: #/api/v1/posts/?author=aline
            posts =posts.filter(authorName__username=authorName)
        return posts 

    def perform_create(self,serializer):
        # the author is whoever owns the token 
        serializer.save(authorName = self.request.user)

@extend_schema(responses = MeSerializer)
@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def me(request, version):
    """The logged-in user's own account and profile."""
    serializer = MeSerializer
    return Response(serializer.data)