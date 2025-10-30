from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)

SCHEMA_URL_NAME = 'api-schema'

documentation_urls = [
    path('schema/', SpectacularAPIView.as_view(), name=SCHEMA_URL_NAME),
    path(
        'schema/swagger-ui/', 
        SpectacularSwaggerView.as_view(url_name=SCHEMA_URL_NAME), 
        name='swagger-ui'
    ),
    path(
        'schema/redoc/', 
        SpectacularRedocView.as_view(url_name=SCHEMA_URL_NAME), 
        name='redoc'
    ),
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(documentation_urls)), 
    path('api/auth/', include('rest_framework.urls', namespace='rest_framework')), 
    path('api/', include([
        path('academics/', include('academics.urls')),
        path('evaluation/', include('evaluation.urls')),
        path('finance/', include('finance.urls')),
        path('institute/', include('core.urls')),
        path('students/', include('students.urls')),
        path('teaching/', include('teaching.urls')),
    ])),
]
