import os
from django.conf import settings
from django.core.files.storage import default_storage
from rest_framework import viewsets
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from escapeapi.models import User
from escapeapi.serializers import UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

@api_view(["POST"])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser])
def upload_profile_image(request):
    image_file = request.FILES.get("image")
    if not image_file:
        return Response({"detail": "No image file provided."}, status=400)
    
    saved_path = default_storage.save(
        os.path.join("profile_images", image_file.name), image_file
    )
    request.user.profile_image = request.build_absolute_uri(
        f"{settings.MEDIA_URL}{saved_path}"
    )
    request.user.save()

    serializer = UserSerializer(request.user)
    return Response(serializer.data)

@api_view(["GET", "PATCH"])
@permission_classes([IsAuthenticated])
def profile(request):
    if request.method == "PATCH":
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    serializer = UserSerializer(request.user)
    return Response(serializer.data)