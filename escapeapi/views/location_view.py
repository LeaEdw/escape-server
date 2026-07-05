from rest_framework import viewsets
from escapeapi.models import Location
from escapeapi.serializers import LocationSerializer


class LocationViewSet(viewsets.ModelViewSet):    
    serializer_class = LocationSerializer
    
    def get_queryset(self):
        game_locations = Location.objects.all()
        location_id = self.request.query_params.get('game', None)
        if location_id is not None:
            game_locations = game_locations.filter(location=location_id)
        return game_locations