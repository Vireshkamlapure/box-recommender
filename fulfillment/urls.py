from django.urls import path
from . import views

# This namespace helps us reverse-lookup URLs later if needed
app_name = 'fulfillment'

urlpatterns = [
    # When a request comes to this path, route it to our view
    path('recommend-box/', views.recommend_box_view, name='recommend-box'),
]