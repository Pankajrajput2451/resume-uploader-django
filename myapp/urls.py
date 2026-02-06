from django.urls import path
from .views import Homeview,CandidateDetailView
urlpatterns = [
    path('',Homeview.as_view(),name='home'),
    path('candidate/<int:id>/', CandidateDetailView.as_view(), name='candidate_detail'),
    
]
