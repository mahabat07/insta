from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import ImageField, BooleanField


class UserProfile(AbstractUser):
    user_image = ImageField(upload_to='photos/', blank=True, null=True)
    bio = models.TextField(null=True, blank=True)
    user_network = models.URLField(null=True, blank=True)
    date_registered = models.DateField(auto_now_add=True)


    def __str__(self):
        return f'{self.first_name},{self.last_name}'


class Follow(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='following')
    following   = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='followers')

    def __str__(self):
        return f'{self.following}, {self.follower}'

    class Meta:
        unique_together = ('follower', 'following')


class Hashtag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='posts')
    description = models.TextField(null=True, blank=True)
    music = models.FileField(upload_to='post_music/', null=True, blank=True)
    hashtags = models.ManyToManyField(Hashtag, blank=True)
    people = models.ManyToManyField(UserProfile, blank=True, related_name='tagged_in_posts')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author},{self.created_at}'


class Content(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='contents')
    file = models.FileField(upload_to='post_files/')

    def __str__(self):
        return f'{self.post},{self.file}'


class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='post_likes')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    like = BooleanField(default = False)

    def __str__(self):
        return f'{self.like},{self.post}'

    class Meta:
        unique_together = ('user', 'post')


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='comments_made')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.post},{self.user}'


class CommentLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='comment_likes')
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, related_name='likes')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user},{self.comment}'

    class Meta:
        unique_together = ('comment', 'user')


class SavePost(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='saved_posts_collection')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user},{self.created_at}'



class SavePostItem(models.Model):
    save_post = models.ForeignKey(SavePost, on_delete=models.CASCADE, related_name='items')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='saved_as')
    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.post},{self.save_post}'

    class Meta:
        unique_together = ('save_post', 'post')


class Story(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='stories')
    file = models.FileField(upload_to='stories/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user},{self.file}'


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    date = models.DateField(auto_now_add=True)


class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete =models.CASCADE)
    author = models.ForeignKey(UserProfile, on_delete= models.CASCADE)
    text = models.TextField( null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='images', null=True, blank=True)
    video = models.FileField(upload_to='videos', null=True, blank=True)


