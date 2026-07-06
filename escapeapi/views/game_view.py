from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from escapeapi.models import Game
from escapeapi.permissions import IsAdminUser
from escapeapi.serializers import EscapeTimeSerializer, GameSerializer


class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all().prefetch_related(
        "locations", "comments", "escapetimes"
    )
    serializer_class = GameSerializer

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

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAdminUser()]
        return [IsAuthenticated()]
