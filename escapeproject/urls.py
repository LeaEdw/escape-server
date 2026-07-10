from django.contrib import admin
from django.urls import include, path
from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token
from escapeapi.views import (
    login_user,
    register_user,
    profile,
    upload_profile_image,
    UserViewSet,
    LocationViewSet,
    GameViewSet,
    UserRatingViewSet,
    EscapeTimeViewSet,
    CommentViewSet,
    ReactionViewSet,
    UserReactionViewSet,
)
from django.conf import settings
from django.conf.urls.static import static

router = routers.DefaultRouter(trailing_slash=False)
router.register(r'users', UserViewSet, basename='user')
router.register(r'locations', LocationViewSet, basename='location')
router.register(r'games', GameViewSet, basename='game')
router.register(r'ratings', UserRatingViewSet, basename='rating')
router.register(r'escapetimes', EscapeTimeViewSet, basename='escapetime')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'reactions', ReactionViewSet, basename='reaction')
router.register(r'userreaction', UserReactionViewSet, basename='userreaction')


urlpatterns = [
    path('', include(router.urls)),
    path('admin/', admin.site.urls),
    path('login', login_user),
    path('register', register_user),
    path('profile', profile),
    path('profile/upload_image', upload_profile_image),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

