from django.contrib.auth import views as auth_views
from django.urls import path, include
from accounts import views as account_views
from reviews import views as review_views
from finance import views as finance_views

urlpatterns = [
    path('', account_views.marketplace, name='home'),  # homepage → marketplace
    path('admin/dashboard/', account_views.admin_dashboard, name='admin_dashboard'),
    # other apps
    path('reviews/', review_views.reviews, name='reviews'),
    path('finance/', finance_views.dashboard, name='finance_dashboard'),
    path('reviews/', review_views.reviews, name='reviews'),
    path('', account_views.marketplace, name='home'),
    path('admin/dashboard/', account_views.admin_dashboard, name='admin_dashboard'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('accounts/', include('accounts.urls')),  # include your app routes

    # 👇 Add these two new routes
    path('admin/edit/<int:account_id>/', account_views.edit_account, name='edit_account'),
    path('admin/mark-sold/<int:account_id>/', account_views.mark_sold, name='mark_sold'),
]

from django.conf import settings
from django.conf.urls.static import static


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





