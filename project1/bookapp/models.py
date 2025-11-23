from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class AddStory(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    story_title=models.CharField(max_length=100)
    author_name=models.CharField(max_length=100)
    options=(
        ("romance","romance"),
        ("mystery","mystery"),
        ("adventure","adventure"),
        ("horror","horror"),
        ("drama","drama"),
        ("science_fiction","science_fiction")
    )
    story_category=models.CharField(max_length=100,choices=options)
    uplode_date=models.DateField(auto_now_add=True)
    uplode_image=models.ImageField(upload_to="story_images",blank=True,null=True)
    story_content=models.TextField()
    likes_story=models.ManyToManyField(User,related_name="liked_stories",blank=True)



    def __str__(self):
        return self.story_title
    
    
    def total_likes(self):
        return self.likes_story.count()
    

class AddNovel(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    novel_title=models.CharField(max_length=100)
    author_name=models.CharField(max_length=100)
    options=(
        ("romance","romance"),
        ("mystery","mystery"),
        ("adventure","adventure"),
        ("horror","horror"),
        ("drama","drama"),
        ("science_fiction","science_fiction")
    )
    novel_category=models.CharField(max_length=100,choices=options)
    uplode_date=models.DateField(auto_now_add=True)
    uplode_image=models.ImageField(upload_to="noval_images",blank=True,null=True)
    novel_content=models.TextField()
    likes_novel=models.ManyToManyField(User,related_name="liked_novels",blank=True)

    


    def __str__(self):
        return self.novel_title
    
    def total_likes(self):
        return self.likes_novel.count()
    
class WatchLater(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE )
    story=models.ForeignKey(AddStory,on_delete=models.CASCADE,null=True,blank=True)
    novel=models.ForeignKey(AddNovel,on_delete=models.CASCADE,null=True,blank=True)

     
    def __str__(self):
        if self.story:
            return f"Story: {self.story.story_title}"
        elif self.novel:
            return f"Novel: {self.novel.novel_title}"
        else:
            return f"WatchLater ({self.user.username})"
        

class Comment(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    story=models.ForeignKey(AddStory,on_delete=models.CASCADE,null=True,blank=True)
    comment=models.TextField()
    added_on=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
class NovelComment(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    novel=models.ForeignKey(AddNovel,on_delete=models.CASCADE,null=True,blank=True)
    comment=models.TextField()
    added_on=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    






