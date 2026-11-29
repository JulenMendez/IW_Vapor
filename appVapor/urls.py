from django.urls import path,include
from . import views
from django.conf.urls.i18n import i18n_patterns

urlpatterns =  [
    path("i18n/", include("django.conf.urls.i18n")),
    path('', views.index , name='index'),
    path('category/<str:category_name>', views.category, name='category'),
    path('dev/<str:dev_name>', views.dev, name='dev'),
    path('search', views.search, name='search'),
    path('games/<str:game_name>', views.game, name='game'),
    path('ajax/search-preview', views.ajax_search_preview, name='ajax_search_preview'),
    path('qtip/game-desc/<str:game_name>', views.qtip_game_desc, name='qtip_game_desc'),    
    path('create-user', views.create_user, name='create_user'),
    path('new-user', views.new_user, name='new_user'),
    path('create-comment', views.create_comment, name="create_comment")
   
]



