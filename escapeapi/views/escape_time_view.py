from rest_framework import viewsets
from escapeapi.models import EscapeTime
from escapeapi.serializers import EscapeTimeSerializer

class EscapeTimeViewSet(viewsets.ModelViewSet):
    serializer_class = EscapeTimeSerializer

    def get_queryset(self):
        queryset = EscapeTime.objects.all()
        user_id = self.request.query_params.get('user')
        if user_id is not None:
            queryset = queryset.filter(user_id=user_id)
        return queryset
