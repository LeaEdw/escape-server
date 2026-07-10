import os
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django.core.files.storage import default_storage
from rest_framework.parsers import MultiPartParser, FormParser

from escapeapi.models import Game, GameImage
from escapeapi.permissions import IsAdminUser
from escapeapi.serializers import (
    EscapeTimeSerializer,
    GameSerializer,
    GameImageSerializer,
)


class GameViewSet(viewsets.ModelViewSet):
    serializer_class = GameSerializer

    def get_queryset(self):
        queryset = Game.objects.all().prefetch_related(
            "locations", "comments", "escapetimes"
        )
        include_archived = self.request.query_params.get("include_archived")
        if include_archived != "true":
            queryset = queryset.filter(active_status=True)
        return queryset

    @action(detail=True, methods=["get"])
    def leaderboard(self, request, pk=None):
        game = self.get_object()
        times = game.escapetimes.filter(approval_status=True).order_by("escape_time")
        serializer = EscapeTimeSerializer(times, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"], permission_classes=[IsAuthenticated])
    def my_time(self, request, pk=None):
        game = self.get_object()
        time = (
            game.escapetimes.filter(user=request.user, approval_status=True)
            .order_by("escape_time")
            .first()
        )
        if not time:
            return Response(None)
        serializer = EscapeTimeSerializer(time)
        return Response(serializer.data)

    @action(
        detail=True,
        methods=["post"],
        parser_classes=[MultiPartParser, FormParser],
        permission_classes=[IsAdminUser],
    )
    def upload_image(self, request, pk=None):
        game = self.get_object()
        image_file = request.FILES.get("image")
        if not image_file:
            return Response({"detail": "No image file provided."}, status=400)
        
        is_primary = request.data.get("is_primary") in ("true", "True", True, "1")
        saved_path = default_storage.save(
            os.path.join("game_images", image_file.name), image_file
        )

        if is_primary:
            game.images.filter(is_primary=True).update(is_primary=False)

        game_image = GameImage.objects.create(
            game=game, image_path=saved_path, is_primary=is_primary
        )
        return Response(GameImageSerializer(game_image).data, status=201)


    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAdminUser()]
        return [IsAuthenticated()]
