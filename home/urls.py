from django.contrib import admin
from django.urls import path
from home import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path ("" , views.index , name = "home"),
    path ("home" , views.index , name = "home"),
    path ("Search" , views.search , name = "search"),
    path("notes/", views.notes_home, name="notes_home"),
    path ("About" , views.About , name = "About"),
    path ("contact" , views.Contact , name = "contact"),
    path('search_videos/', views.search_videos, name='search_videos'),
    path("notes/create-library/", views.create_library, name="create_library"),
    path("notes/library/<int:library_id>/", views.view_library, name="view_library"),
    path("notes/libraries/", views.library_list, name="library_list"),
    path("notes/upload/", views.upload_note, name="upload_note"),
    path("notes/delete/<int:note_id>/", views.delete_note, name="delete_note"),
    path("notes/note/<int:note_id>/", views.note_detail, name="note_detail"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
