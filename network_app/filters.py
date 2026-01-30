from django_filters import FilterSet
from .models import  Follow

class FollowFilter(FilterSet):
    class Meta:
        model = Follow
        fields = {
            'following':['exact'],
            'follower':['exact']
        }