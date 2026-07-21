from rest_framework import serializers
from escapeapi.models import Comment, EscapeTime, User


class CommentUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name", "profile_image"]


class CommentSerializer(serializers.ModelSerializer):
    user = CommentUserSerializer(read_only=True)
    is_locked = serializers.SerializerMethodField()
    read_only_fields = ["user", "is_removed", "removed_at", "removed_by"]

    def to_representation(self, instance):
            data = super().to_representation(instance)
            if instance.is_removed:
                data["content"] = "Removed by admin"
            return data


    class Meta:
        model = Comment
        fields = [
            "id",
            "user",
            "game",
            "title",
            "comment_body",
            "is_spoiler",
            "is_locked",
            "created_at",
        ]
        extra_kwargs = {"game": {"write_only": True}}

    def _user_has_escape_time(self, obj):
        request = self.context.get("request")
        user = getattr(request, "user", None)
        if not user or not user.is_authenticated:
            return False
        return EscapeTime.objects.filter(user=user, game=obj.game).exists()
    
    def get_is_locked(self, obj):
        return bool(obj.is_spoiler) and not self._user_has_escape_time(obj)
    