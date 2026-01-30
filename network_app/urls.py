from .views import  (UserProfileListAPIView  ,UserProfileDetailAPIView  , FollowListAPIView ,FollowDetailAPIView ,HashtagViewSet,
                     PostListAPIView ,PostDetailAPIView , ContentAPIView ,ContentListAPIView, PostLikeListAPIView ,PostLikeDetailAPIView ,
                     CommentViewSet, CommentLikeViewSet, SavePostViewSet,
                     SavePostItemViewSet, StoriesViewSet,RegisterView,LogoutView, LoginView)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'hashtag', HashtagViewSet)
router.register(r'comment', CommentViewSet)
router.register(r'comment_like', CommentLikeViewSet)
router.register(r'save_post', SavePostViewSet)
router.register(r'post_item', SavePostItemViewSet)
router.register(r'stories', StoriesViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/',UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('follow/', FollowListAPIView.as_view(), name='follow_list'),
    path('follow/<int:pk>/',FollowDetailAPIView.as_view(), name='follow_detail'),
    path('post/', PostListAPIView.as_view(), name='post_list'),
    path('post/<int:pk>/', PostDetailAPIView.as_view(), name='post_detail'),
    path('postlike/',PostLikeListAPIView.as_view(), name= 'postlike_list'),
    path('postlike/<int:pk>/', PostLikeDetailAPIView.as_view(), name= 'postlike_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('login/', LoginView.as_view(), name= 'login'),
    path('content/', ContentListAPIView.as_view(), name='content_list'),
    path('content/', ContentAPIView.as_view(), name='content_detail')
]
