# from django.urls import include,path
# from django.conf.urls.static import static
# # from . import settings
# from django.conf import settings
#
# urlpatterns = [
#     path("furni/", include("FurniAPP.urls")),
#     path("",include("AuthAPP.urls"))
# ]
# urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    path("furni/", include("FurniAPP.urls")),
    path("", include("AuthAPP.urls")),
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)