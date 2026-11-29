from django.shortcuts import render, redirect
from django.http import HttpRequest, QueryDict, HttpResponse, Http404
from . import services, models, forms

# Create your views here.



def index(request:HttpRequest):
    context:dict = {}
    context["big_sales"] = services.get_big_sale()
    context["title_list"], context["games_list"] = services.get_shop_games()
    
    return render(request, 'shop/shop_main.html', context)


def category(request:HttpRequest, category_name:str):
    context:dict = {}

    context["tag"] = services.get_tag_by_name(category_name)

    if not isinstance(context["tag"], models.Tag):
        return HttpResponse(context["tag"])

    context["games_list"] = services.get_games_by_tag(context["tag"], 3)
    
    return render(request, 'shop/category.html', context)


def dev(request:HttpRequest, dev_name:str):
    context:dict = {}

    context["developer"] = services.get_dev_by_name(dev_name)

    if not isinstance(context["developer"], models.Dev):
        return HttpResponse(context["developer"])

    context["games_list"] = services.get_games_by_dev(context["developer"], 3)
    
    return render(request, 'shop/developer.html', context)


def search(request:HttpRequest):
    query_string:str = request.META.get('QUERY_STRING', '')
    query_dict:QueryDict = QueryDict(query_string, encoding="UTF-8")
    name:str = query_dict.get('name', '')

    context:dict = {}
    context["games_list"] = services.search_games_by_title(name)

    return render(request, 'shop/search2.html', context)



def game(request:HttpRequest, game_name:str):
    context:dict = {}

    context["game"] = services.get_game_by_title(game_name)

    if not isinstance(context["game"], models.Game):
        return HttpResponse(context["game"])

    context["form"] = forms.FormComentario()

    
    return render(request, 'shop/store_main.html', context)






def ajax_search_preview(request:HttpRequest):
    query_string:str = request.META.get('QUERY_STRING', '')
    query_dict:QueryDict = QueryDict(query_string, encoding="UTF-8")
    name:str = query_dict.get('name', '')

    context:dict = {}
    context["games_list"] = services.search_games_by_title(name)[:3]

    return render(request, 'shop/searchPreview.html', context)



def qtip_game_desc(request:HttpRequest, game_name:str):
    game_desc:str = services.get_game_by_title(game_name).short_description
    
    return HttpResponse(game_desc)


def create_user(request:HttpRequest):
    return render(request, 'createUSer.html')



def new_user(request:HttpRequest):
    if request.method != "POST":
        raise Http404()

    username:str = request.POST.get("accountName", "")
    password:str = request.POST.get("accountPassword", "")

    if (not username or not password):
        return render(request, 'createUser.html', {"invalid_user": True})

    result:bool = services.create_new_user(username, password)

    #Si nuevo usuario correcto
    if (result):
        return render(request, 'userCreated.html')

    #si nuevo usuario invalido
    else:
        return render(request, 'createUser.html', {"invalid_user": True})



def create_comment(request:HttpRequest):
    if request.method != "POST":
        raise Http404()

    form = forms.FormComentario(request.POST)
    

    if not form.is_valid():
        return redirect(request.META["HTTP_REFERER"])
    
    game_url = request.POST.get("game_url", "")
    result:bool = services.create_comment(form.cleaned_data, game_url)

    return redirect(request.META["HTTP_REFERER"])

    
