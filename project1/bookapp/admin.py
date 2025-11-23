from django.contrib import admin
from bookapp.models import AddStory,AddNovel,Comment

# Register your models here.

# admin.site.register(AddStory)
# admin.site.register(AddNovel)
# admin.site.register(Comment)


class AddStoryAdmin(admin.ModelAdmin):
    exclude=["user","likes_story"]
    def save_model(self,request,obj,form,change):
        if not change:
            obj.user=request.user
        super().save_model(request,obj,form,change)
admin.site.register(AddStory, AddStoryAdmin)





class AddNovelAdmin(admin.ModelAdmin):
    exclude=["user","likes_novel"]
    def save_model(self,request,obj,form,change):
        if not change:
            obj.user=request.user
        super().save_model(request,obj,form,change)
admin.site.register(AddNovel, AddNovelAdmin)







