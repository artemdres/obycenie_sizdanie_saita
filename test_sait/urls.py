"""
URL configuration for test_sait project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from test_sait.obrabociki import *





urlpatterns = [
    path('admin/', admin.site.urls),
    path("artem/", artem),
    path("secret/<int:secret_id_1>/", secret),
    path("", glavna, name="glavna"),
    path("book/<int:book_id>/", book),
    path("books/", books),
    path("rabotniki/", rabotniki),
    path("rabotnik/<int:rabotnik_id>", rabotnik),
    path("dobavit_knigy", dobavit_knigy ),
    path("dobavit_rabotnika", dobavit_rabotnika),
    path("dobavit_rabotnika2", dobavit_rabotnika2),
    path("dobavlenie_knigi2", dobavlenie_knigi2 ),
    path("events/", events),
    path("dobavlenie_event/", dobavlenie_event),
    path("event/<int:event_id>/", event),
    path("accounts/login/", accounts_login),
    path("accounts/logout/", accounts_logout)
]
