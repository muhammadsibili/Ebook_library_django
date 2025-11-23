from bookapp.models import WatchLater

def watchlater_count(request):
    if request.user.is_authenticated:
        count=WatchLater.objects.filter(user=request.user).count()
        return{'count':count}
    else:
        return{'count':0}