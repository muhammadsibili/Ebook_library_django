from django.shortcuts import render,redirect
from django.views import View
from bookapp.forms import RegisterForm,LoginForm,AdminStory,AdminNovel
from bookapp.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from bookapp.models import AddStory,AddNovel,WatchLater,Comment,NovelComment
from django.core.paginator import Paginator
import textwrap 
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import user_passes_test,login_required


# Create your views here.


class UserRegisterView(View):
    def get(self,request):
        forms=RegisterForm()
        return render(request,"register.html",{'forms':forms})
    def post(self,request):
        firstname=request.POST.get("first_name")
        username=request.POST.get("username")
        email=request.POST.get("email")
        password=request.POST.get("password")
        password2=request.POST.get("password2")
        if password == password2:
            try:
                User.objects.create_user(first_name=firstname,username=username,email=email,password=password)
                messages.success(request,"Registration Successfull ! now you can login")
                return redirect("user_login")
            except:
                messages.warning(request,"Registration Failed")
                return redirect("user_register")
        else:
            messages.warning(request,"Please enter the correct password")
            return redirect("user_register")
     
class UserLoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"login.html",{'form':form})
    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        res=authenticate(username=username,password=password)
        if res:
            login(request,res)
            messages.success(request,"Login Successfull")
            
            if res.is_superuser:
             return redirect("admin_home")
            return redirect("home_view")
        else:
            messages.warning(request,"Login Failed ! inavlid username or password")
            return redirect("user_login")
        
class ForgetPasswordView(View):
    def get(self,request):
        form=RegisterForm()
        return render(request,"forget_password.html",{"form":form})
    def post(self,request):
        username=request.POST.get("username")
        email=request.POST.get("email")
        new_psw=request.POST.get("password")
        confirm_psw=request.POST.get("password2")
        try:
         if new_psw == confirm_psw:
            user=User.objects.get(username=username,email=email)
            user.set_password(new_psw)
            user.save()
            messages.success(request,"Password changed successfully! now you can login")
            return redirect("user_login")
         else:
             messages.warning(request,"Password incorrect! Please enter password correctly")
             return redirect("user_forget_password")
        except:
            messages.error(request,"User not found! incorrect username or email ")
            return redirect("user_forget_password")
        
def login_required(fn):
    def wrapper(request,*args,**kwargs):
        if not request.user.is_authenticated:
            return redirect("user_login")
        else:
            return fn (request,*args,**kwargs)
    return wrapper
        
@method_decorator(login_required,name='dispatch')  
class HomeView(View):
    def get(self,request):
        table1=AddStory.objects.all()
        table2=AddNovel.objects.all()
        return render(request,"home.html",{"table1":table1,"table2":table2})
    
    
# class StoryDetailView(View):
#     def get(self,request,**kwargs):
#         story_id=kwargs.get("id")
#         detail=AddStory.objects.get(id=story_id)
#         story_cmt=Comment.objects.filter(story=detail).order_by("-id")
#         return render(request,"story_detail.html",{'story_detail':detail,'story_cmt':story_cmt})

class StoryDetailView(View):
    def get(self,request,**kwargs):
        story_id=kwargs.get("id")
        detail=AddStory.objects.get(id=story_id)

        #  Auto-split the story text into chunks for pagination
        story_text = textwrap.wrap(detail.story_content, width=1200)  # ~1200 chars per page
        paginator = Paginator(story_text, 1)  # 1 chunk per page
        page = request.GET.get("page")
        page_obj = paginator.get_page(page)
        story_cmt = Comment.objects.filter(story=detail).order_by("-id")

        return render(request, "story_detail.html", {
            'story_detail': detail,
            'page_obj': page_obj,  # 👈 your paginated story content
            'story_cmt': story_cmt,
        })
    
# class NovelDetailView(View):
#     def get(self,request,**kwargs):
#         novel_id=kwargs.get("id")
#         detail=AddNovel.objects.get(id=novel_id)
#         novel_cmt=NovelComment.objects.filter(novel=detail).order_by("-id")
#         return render(request,"novel_detail.html",{'novel_detail':detail,'novel_cmt':novel_cmt})


class NovelDetailView(View):
    def get(self, request, **kwargs):
        novel_id = kwargs.get("id")
        detail = AddNovel.objects.get(id=novel_id)

        # ➤ Auto-split long novel text into pages (same as story pagination)
        novel_text = textwrap.wrap(detail.novel_content, width=1200)
        paginator = Paginator(novel_text, 1)  # 1 part per page
        page = request.GET.get("page")
        page_obj = paginator.get_page(page)

        # comments
        novel_cmt = NovelComment.objects.filter(novel=detail).order_by("-id")

        return render(request, "novel_detail.html", {
            'novel_detail': detail,
            'page_obj': page_obj,
            'novel_cmt': novel_cmt,
        })

class AllstoryView(View):
    def get(self,request):
        story=AddStory.objects.all()
        return render(request,"all_story.html",{'story':story})


    
class AllNovelView(View):
    def get(self,request):
        novel=AddNovel.objects.all()
        return render(request,"all_novel.html",{'novel':novel})
    

class StoryCategory(View):
    def get(self,request,story_category):
        story=AddStory.objects.filter(story_category=story_category)
        return render(request,"all_story.html",{"story":story,"category":story_category})


class NovelCategory(View):
    def get(self,request,novel_category):
        novel=AddNovel.objects.filter(novel_category=novel_category)
        return render(request,"all_novel.html",{"novel":novel,"category":novel_category})
    

class CreateStory(View):
    def get(self,request):
        table1=AddStory.objects.all()
        return render(request,"uplode_story.html",{'write_story':table1})
    def post(self,request):
        story_title=request.POST.get("story_title")
        author_name=request.POST.get("author_name")
        story_category=request.POST.get("story_category")
        uplode_date=request.POST.get("uplode_date")
        uplode_image=request.FILES.get("uplode_image")  
        story_content=request.POST.get("story_content")

        if AddStory.objects.filter(story_title__iexact=story_title).exists():
            messages.warning(request, "A story with this title already exists!")
            return redirect("create_story")

        AddStory.objects.create(
          user=request.user,
          story_title=story_title,
          author_name=author_name,
          story_category=story_category,
          uplode_date=uplode_date,
          uplode_image=uplode_image,
          story_content=story_content
        )
        messages.success(request,"Your story has been publised successsfully")
        return redirect("my_story")  
    
class CreateNovel(View):
    def get(self,request):
        table2=AddNovel.objects.all()
        return render(request,"uplode_novels.html",{'write_novel':table2})
    def post(self,request):
        novel_title=request.POST.get("novel_title")
        author_name=request.POST.get("author_name")
        novel_category=request.POST.get("novel_category")
        uplode_date=request.POST.get("uplode_date")
        uplode_image=request.FILES.get("uplode_image")  
        novel_content=request.POST.get("novel_content")

        if AddNovel.objects.filter(novel_title__iexact=novel_title).exists():
            messages.warning(request,"A novel with this title already exists!")
            return redirect("create_novel")

        AddNovel.objects.create(
          user=request.user,
          novel_title=novel_title,
          author_name=author_name,
          novel_category=novel_category,
          uplode_date=uplode_date,
          uplode_image=uplode_image,
          novel_content=novel_content
        )
        messages.success(request,"Your novel has been publised successsfully")
        return redirect("my_novel")  
    


class MyStory(View):
    def get(self,request):
        stories=AddStory.objects.filter(user=request.user)
        return render(request,"my_story.html",{'stories':stories})
    
class MyNovel(View):
    def get(self,request):
        novels=AddNovel.objects.filter(user=request.user)
        return render(request,"my_novel.html",{'novels':novels})
    
# class CrudMyStory(View):
#     def get(self,request,**kwargs):
#         ids=kwargs.get("id")
#         cruds=AddStory.objects.get(id=ids)
#         story_cmt=Comment.objects.filter(story=cruds).order_by("-id")
#         return render(request,"crud_story.html",{'crud':cruds,'comment':story_cmt})

class CrudMyStory(View):
    def get(self, request, **kwargs):
        ids = kwargs.get("id")
        cruds = AddStory.objects.get(id=ids)

      
        story_text = textwrap.wrap(cruds.story_content, width=1200)
        paginator = Paginator(story_text, 1)
        page = request.GET.get("page")
        page_obj = paginator.get_page(page)

        story_cmt = Comment.objects.filter(story=cruds).order_by("-id")

        return render(request, "crud_story.html", {
            'crud': cruds,
            'comment': story_cmt,
            'page_obj': page_obj
        })

    
  
# class CrudMyNovel(View):
#     def get(self,request,**kwargs):
#         ids=kwargs.get("id")
#         cruds=AddNovel.objects.get(id=ids)
#         novel_cmt=NovelComment.objects.filter(novel=cruds).order_by("-id")

#         return render(request,"crud_novel.html",{'crud':cruds,'comment':novel_cmt})

class CrudMyNovel(View):
    def get(self, request, **kwargs):
        ids = kwargs.get("id")
        cruds = AddNovel.objects.get(id=ids)

       
        novel_text = textwrap.wrap(cruds.novel_content, width=1200)
        paginator = Paginator(novel_text, 1)
        page = request.GET.get("page")
        page_obj = paginator.get_page(page)

        novel_cmt = NovelComment.objects.filter(novel=cruds).order_by("-id")

        return render(request, "crud_novel.html", {
            'crud': cruds,
            'comment': novel_cmt,
            'page_obj': page_obj
        })

    
class UpdateStory(View):
    def get(self,request,**kwargs):
        ids=kwargs.get("id")
        update=AddStory.objects.get(id=ids, user=request.user)
        return render(request,"update_story.html",{'update':update})

    def post(self,request,**kwargs):
        ids=kwargs.get("id")
        update=AddStory.objects.get(id=ids, user=request.user)

        update.story_title=request.POST.get("story_title")
        update.author_name=request.POST.get("author_name")
        update.story_category=request.POST.get("story_category")
        update.uplode_date=request.POST.get("uplode_date")
        update.story_content=request.POST.get("story_content")
        if "uplode_image" in request.FILES:
            update.uplode_image=request.FILES["uplode_image"]
            update.save()
            messages.success(request, "Your story has been updated successfully with a new image")
            return redirect("my_story")
        else:
            update.save()
            messages.success(request, "Your story has been updated successfully (image not changed)")
            return redirect("my_story")
        
class UpdateNovel(View):
    def get(self,request,**kwargs):
        ids=kwargs.get("id")
        update=AddNovel.objects.get(id=ids, user=request.user)
        return render(request,"update_novel.html",{'update':update})

    def post(self,request,**kwargs):
        ids=kwargs.get("id")
        update=AddNovel.objects.get(id=ids, user=request.user)

        update.novel_title=request.POST.get("novel_title")
        update.author_name=request.POST.get("author_name")
        update.novel_category=request.POST.get("novel_category")
        update.uplode_date=request.POST.get("uplode_date")
        update.novel_content=request.POST.get("novel_content")
        if "uplode_image" in request.FILES:
            update.uplode_image=request.FILES["uplode_image"]
            update.save()
            messages.success(request, "Your novel has been updated successfully with a new image")
            return redirect("my_novel")
        else:
            update.save()
            messages.success(request, "Your novel has been updated successfully (image not changed)")
            return redirect("my_novel")
        
        
class DeleteStory(View):
    def get(self,request,**kwargs):
        story_id=AddStory.objects.get(id=kwargs.get("id"))
        story_id.delete()
        messages.warning(request,"Your story has been deleted successfully")

        return redirect("my_story")
    
class DeleteNovel(View):
    def get(self,request,**kwargs):
        novel_id=AddNovel.objects.get(id=kwargs.get("id"))
        novel_id.delete()
        messages.warning(request,"Your novel has been deleted successfully")
        return redirect("my_novel")
    
class WacthLaterView(View):
    def get(self,request):
        story_later=WatchLater.objects.filter(user=request.user,story__isnull=False)
        novel_later=WatchLater.objects.filter(user=request.user,novel__isnull=False)
        return render(request,"watchlater.html",{'story_later':story_later,'novel_later':novel_later})
    def post(self,request):
        story_id=request.POST.get("story_id")
        novel_id=request.POST.get("novel_id")

        if story_id:
            WatchLater.objects.get_or_create(user=request.user,story_id=story_id)
            messages.success(request,"Story added to watchlater")
        elif novel_id:
            WatchLater.objects.get_or_create(user=request.user,novel_id=novel_id)
            messages.success(request,"Novel added to watchlater")
        else:
            messages.warning(request,"Invalid request")
        return redirect("watch_later")
    
class RemoveWatchLaterView(View):
    def get(self,request):
        story_id=WatchLater.objects.filter(user=request.user)
        novel_id=WatchLater.objects.filter(user=request.user)
        return render(request,"watchlater.html",{'story_id':story_id,'novel_id':novel_id})
    def post(self,request,**kwargs):
        watchlater_id=kwargs.get("id")
        delete=WatchLater.objects.filter(id=watchlater_id, user=request.user)
        delete.delete()
        messages.success(request, "Removed from Watch Later")
        return redirect('watch_later') 

class StoryCommentView(View):
    def get(self,request,**kwargs):
        story_id=kwargs.get("id")
        ids=AddStory.objects.get(id=story_id)
        story_cmt=Comment.objects.filter(story=ids).order_by("-id")
        return render(request,"story_detail.html",{'story_cmt':story_cmt,'story_detail':ids})
    def post(self,request,**kwargs):
        story_id=kwargs.get("id")
        ids=AddStory.objects.get(id=story_id)
        comment_text=request.POST.get("comment")
        if comment_text:
            Comment.objects.create(
                user=request.user,
                story=ids,
                comment=comment_text
            )
            return redirect("story_view",id=story_id)
        
class NovelCommentView(View):
    def get(self,request,**kwargs):
        novel_id=kwargs.get("id")
        ids=AddNovel.objects.get(id=novel_id)
        novel_cmt=NovelComment.objects.filter(novel=ids).order_by("-id")
        return render(request,"novel_detail.html",{'novel_cmt':novel_cmt,'novel_detail':ids})
    def post(self,request,**kwargs):
        novel_id=kwargs.get("id")
        ids=AddNovel.objects.get(id=novel_id)
        comment_text=request.POST.get("comment")
        if comment_text:
            NovelComment.objects.create(
                user=request.user,
                novel=ids,
                comment=comment_text
            )
            return redirect("novel_view",id=novel_id)
        

class StoryLikesView(View): 
    def get(self,request,**kwargs):
        story_id=kwargs.get("id")
        return redirect("story_view", id=story_id)
    def post(self,request,**kwargs):
        story_id=kwargs.get("id")  
        story=AddStory.objects.get(id=story_id)  
        user=request.user
        if user in story.likes_story.all():
            story.likes_story.remove(user)
        else:
            story.likes_story.add(user)

        return redirect("story_likes", id=story_id)
    

class NovelLikesView(View): 
    def get(self,request,**kwargs):
        novel_id=kwargs.get("id")
        return redirect("novel_view", id=novel_id)
    def post(self,request,**kwargs):
        novel_id=kwargs.get("id")  
        novel=AddNovel.objects.get(id=novel_id)  
        user=request.user
        if user in novel.likes_novel.all():
            novel.likes_novel.remove(user)
        else:
            novel.likes_novel.add(user)

        return redirect("novel_likes", id=novel_id)


class SearchBarView(View):
    def get(self, request):
        query=request.GET.get("q") 
        if query:
            story = AddStory.objects.filter(story_title__icontains=query)
            novel = AddNovel.objects.filter(novel_title__icontains=query)
        # else:
        #     story = AddStory.objects.all()
        #     novel = AddNovel.objects.all()
        return render(request, "search_bar.html", { "story": story,"novel": novel,"query": query, })
    

class LogoutView(View):
    def get(self,request):
        logout(request)
        messages.warning(request,"Logout Successfull")
        return redirect("user_login")

#  From Here onwards the settings of the admin is going   

class AdminHome(View):
    def get(self,request):    
     stories = AddStory.objects.all()
     novels = AddNovel.objects.all()
     return render(request,"admin_home.html",{"stories":stories,"novels":novels})

def admin(user):
    return user.is_superuser 

@method_decorator(user_passes_test(admin),name='dispatch')
class AdminStoryCreateView(View):
    def get(self,request):
        form=AdminStory()
        return render(request,"admin_story_create.html",{'form':form})
    def post(self,request):
        form=AdminStory(request.POST,request.FILES)
        if form.is_valid():
            instance=form.save(commit=False)   
            instance.user=request.user      
            instance.save()   
            messages.success(request,"Story Created Successfully")
            return redirect("admin_home")    

class AdminStoryUpdateView(View):
    def get(self,request,**kwargs):
        story=AddStory.objects.get(id=kwargs.get("id"))
        form=AdminStory(instance=story)
        return render(request,"admin_update_story.html",{"form": form})

    def post(self,request,**kwargs):
        story=AddStory.objects.get(id=kwargs.get("id"))
        form = AdminStory(request.POST,request.FILES,instance=story)
        if form.is_valid():
            if not form.story_category:
                form.story_category=form.cleaned_data.get("story_category") 
            form.save()
            messages.success(request,"Story updated successfully")
            return redirect("admin_home")
        messages.warning(request,"Updation Failed")
        return render(request,"admin_update_story.html",{"form": form})
    
class AdminDeleteStoryView(View):
    def get(self,request,**kwargs):
        story=AddStory.objects.get(id=kwargs.get("id"))
        story.delete()
        messages.warning(request,"Story Deleted successfully")
        return redirect("admin_home")



def admin(user):
    return user.is_superuser 

@method_decorator(user_passes_test(admin),name='dispatch')
class AdminNovelCreateView(View):
    def get(self,request):
        form=AdminNovel()
        return render(request,"admin_novel_create.html",{'form':form})
    def post(self,request):
        form=AdminNovel(request.POST,request.FILES)
        if form.is_valid():
            instance=form.save(commit=False)   
            instance.user=request.user      
            instance.save()   
            messages.success(request,"Novel Created Successfully")
            return redirect("admin_home")    

class AdminNovelUpdateView(View):
    def get(self,request,**kwargs):
        novel=AddNovel.objects.get(id=kwargs.get("id"))
        form=AdminNovel(instance=novel)
        return render(request,"admin_update_novel.html",{"form":form})

    def post(self,request,**kwargs):
        novel=AddNovel.objects.get(id=kwargs.get("id"))
        form=AdminNovel(request.POST,request.FILES,instance=novel)
        if form.is_valid():
            if not form.novel_category:
                form.novel_category=form.cleaned_data.get("novel_category") 

            form.save()
            messages.success(request,"Novel updated successfully")
            return redirect("admin_home")
        messages.warning(request,"Updation Failed")
        return render(request,"admin_update_novel.html",{"form":form})
    
class AdminDeleteNovelView(View):
    def get(self,request,**kwargs):
        novel=AddNovel.objects.get(id=kwargs.get("id"))
        novel.delete()
        messages.warning(request,"Novel Deleted successfully")
        return redirect("admin_home")
    




    
        
    
    



    



            


 


    
    


    


        






    



