from rest_framework import serializers
from escapeapi.models import EscapeTime, User

class EscapeTimeUserSerializer(serializers.ModelSerializer):
    class Meta: 
        model = User
        fields = ["id", "username", "profile_image"]

class EscapeTimeSerializer(serializers.ModelSerializer):
    user = EscapeTimeUserSerializer(read_only=True)
    class Meta:
        model = EscapeTime
        fields = ['id', 'user', 'game', 'approval_status', 'escape_time', 'submitted_at', 'admin_notes']
        read_only_fields = ['approval_status', 'submitted_at']