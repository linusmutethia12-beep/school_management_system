from django.contrib import admin
from django.urls import path, include
from school_settings.views import dashboard
from django.contrib.auth import views as auth_views  # import logout view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # main dashboard
    path('', dashboard, name='dashboard'),

    # students module
    path('students/', include('students.urls')),

    # teachers module
    path('teachers/', include('teacher.urls')),

    # logout
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    
    # attendance module
    path('attendance/', include('attendance.urls')),
    # exams module
    path('exams/', include('exams.urls')),
    # fees module
    path('fees/', include('fees.urls')),
    #reports module
    path('reports/', include('reports.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)