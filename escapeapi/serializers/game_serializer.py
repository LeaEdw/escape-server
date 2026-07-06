from rest_framework import serializers
from escapeapi.models import Game, GameImage, Location
from .location_serializer import LocationSerializer
from .comment_serializer import CommentSerializer

class GameImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameImage
        fields = ["id", "image_path", "is_primary"]


class GameSerializer(serializers.ModelSerializer):
    images = GameImageSerializer(many=True, read_only=True)
    locations = LocationSerializer(many=True, read_only=True)
    location_ids = serializers.PrimaryKeyRelatedField(
        queryset = Location.objects.all(),
        many = True,
        write_only = True,
        source = 'locations'
    )
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Game
        fields = [
            "id",
            "title",
            "description",
            "difficulty",
            "active_status",
            "number_of_players",
            "age_recommendation",
            "locations",
            "location_ids",
            "images",
            "comments",
        ]