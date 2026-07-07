from rest_framework import serializers
from escapeapi.models import User, Game


class UserFavoriteGameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Game
        fields = ["id", "title"]


class UserSerializer(serializers.ModelSerializer):
    favorite_game = UserFavoriteGameSerializer(read_only=True)
    favorite_game_id = serializers.PrimaryKeyRelatedField(
        queryset=Game.objects.all(),
        source="favorite_game",
        write_only=True,
        required=False,
        allow_null=True,
    )
    wants_to_play_next = UserFavoriteGameSerializer(read_only=True)
    wants_to_play_next_id = serializers.PrimaryKeyRelatedField(
        queryset=Game.objects.all(),
        source="wants_to_play_next",
        write_only=True,
        required=False,
        allow_null=True,
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "profile_image",
            "is_admin",
            "created_at",
            "about_me",
            "favorite_game",
            "favorite"
            "_game_id",
            "wants_to_play_next",
            "wants_to_play_next_id",
        ]
