from Api.views import home, create_event, create_participant, create_category, dashboard, event_detail, update_event,update_participant,update_category, delete_event,delete_category,delete_participant, search_events
from django.urls import path
urlpatterns = [
    path('', home, name='home'),
    path('event/', create_event, name='event'),
    path('participant/', create_participant, name='participant'),
    path('category/', create_category, name='category'),
    path('dashboard/',dashboard,name='dashboard'),
    path('event/<int:id>/', event_detail, name='event_detail'),
    path('event/update/<int:event_id>/', update_event, name='edit_event'),
    path('event/delete/<int:id>/', delete_event, name='delete_event'),
    path('participant/update/<int:participant_id>/', update_participant, name='edit_participant'),
    path('participant/delete/<int:id>/', delete_participant, name='delete_participant'),
    path('category/update/<int:category_id>/', update_category, name='edit_category'),
    path('category/delete/<int:id>/', delete_category, name='delete_category'),
    path('search/', search_events, name='search_events'),
]
