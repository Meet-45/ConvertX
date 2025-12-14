from django.urls import path
from home import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("",views.converti, name='converti'),
    path('jpconvert/', views.convertjp, name='convertjp'), 
    path("ppconvert/",views.convertp,name='convertp'),
    path("phconvert/",views.converth,name='converth'),
    path("hpconvert/",views.converthp,name='converthp'),
    path("pdconvert/",views.convertd,name='convertd'),
    path("pdfmerge/",views.pdfmerge,name='merged'),
    path("pdfedit/",views.pdfedit,name='edited'),
    path("ex/",views.ex,name='ex.html')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
