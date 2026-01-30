from .models import  (UserProfile, Follow, Hashtag, Post,
                      Content, PostLike, Comment, CommentLike, SavePost,
                      SavePostItem, Story)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user



class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name','user_image']


class FollowDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['follower','following']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    followers_count = serializers.IntegerField(read_only=True)
    following_count = serializers.IntegerField(read_only=True)
    posts_count = serializers.IntegerField(read_only=True)
    is_following = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = UserProfile
        fields = ['first_name','last_name','user_image','bio','user_network','date_registered']

        def get_is_following(self, obj):
            request = self.context.get('request')
            if not request or not request.user.is_authenticated:
                return False
            return obj.followers.filter(follower=request.user).exists()


class FollowListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['follower']


class HashtagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = '__all__'

class HashtagSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hashtag
        fields = ['id', 'name']


class PostListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['author','created_at']


class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = '__all__'


class ContentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = ['id','post','file']


class PostDetailSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField()
    content = ContentListSerializer(source='content_set', many=True, read_only=True)
    hashtags = HashtagSimpleSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(read_only=True)
    comments_count = serializers.IntegerField(read_only=True)
    is_liked = serializers.SerializerMethodField()
    is_saved = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['author','description','music','hashtags','people','created_at']

        def get_is_liked(self, obj):
            user = self.context['request'].user
            return obj.likes.filter(user=user).exists() if user.is_authenticated else False

        def get_is_saved(self, obj):
            user = self.context['request'].user
            if not user.is_authenticated:
                return False
            return SavePostItem.objects.filter(save_list__user=user, post=obj).exists()


class PostLikeListSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['post']



class PostLikeDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['user','post','like']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = '__all__'


class SavePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavePost
        fields = '__all__'


class SavePostItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SavePostItem
        fields = '__all__'


class StorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Story
        fields = '__all__'

        