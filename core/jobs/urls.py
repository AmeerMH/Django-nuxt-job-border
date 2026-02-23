from django.urls import path
from .views import BrowsJobsView, CatogoryListView, CreateJobView, JobsDetailView, NewestJobsView

urlpatterns = [
    path('newest/', NewestJobsView.as_view(), name='newest-jobs'),
    path('<int:pk>/', JobsDetailView.as_view(), name='job-detail'),
    path('categories/', CatogoryListView.as_view(), name='catogory-list'),
    path('', BrowsJobsView.as_view(), name='browse-jobs'),
    path('create/', CreateJobView.as_view(), name='create-job'),
    path('my/', CreateJobView.as_view(), name='my-jobs'),
    path('<int:pk>/edit/', CreateJobView.as_view(), name='my-job-detail'),
    path('<int:pk>/delete/', CreateJobView.as_view(), name='my-job-delete'),
]