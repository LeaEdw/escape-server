from rest_framework import viewsets, permissions
from escapeapi.models import Comment
from escapeapi.serializers import CommentSerializer

class IsCommentOwner(permissions.BasePermission):
    def has_object_permission(self, request, view ,obj):
        return obj.user == request.user

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Comment.objects.all().select_related("user", "game").order_by("created_at")
        game_id = self.request.query_params.get("game")
        if game_id:
            queryset = queryset.filter(game_id=game_id)
        return queryset
    
    def get_permissions(self):
        if self.action in ["update", "partial_update", "destroy"]:
            return [permissions.IsAuthenticated(), IsCommentOwner()]
        return [permissions.IsAuthenticated()]
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
