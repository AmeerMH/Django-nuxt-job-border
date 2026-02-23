from django.shortcuts import render
from rest_framework.views import  APIView
from rest_framework.response import Response
from rest_framework import status, permissions,authentication
from .models import Catogory, Job
from .serializers import CatogorySerializer, JobSerializer, JobDetailSerializer
# Create your views here.

class NewestJobsView(APIView):


    def get(self, request):
        jobs = Job.objects.all()[:10]
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class JobsDetailView(APIView):


    def get(self, request, pk):
        try:
            job = Job.objects.get(pk=pk)
        except Job.DoesNotExist:
            return Response(
                {"error": "Job not found"}, 
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = JobDetailSerializer(job)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
class CatogoryListView(APIView):

    def get(self, request):
        catogories = Catogory.objects.all()
        serializer = CatogorySerializer(catogories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)    
    
    
    
class BrowsJobsView(APIView):

    def get(self, request):
        jobs = Job.objects.all()
        category_id = request.query_params.get('categories')
        if category_id:
            jobs = jobs.filter(catogort_id=category_id)
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
       
       
class CreateJobView(APIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, pk):
        try:
            job = Job.objects.get(pk=pk, created_by=request.user)
        except Job.DoesNotExist:
            return Response(
                {"error": "Job not found or you do not have permission to delete"}, 
                status=status.HTTP_404_NOT_FOUND
            )
        job.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)  
    

    def put(self, request, pk):
        try:
            job = Job.objects.get(pk=pk, created_by=request.user)
        except Job.DoesNotExist:
            return Response(
                {"error": "Job not found or you do not have permission to edit"}, 
                status=status.HTTP_404_NOT_FOUND
            )
        data = request.data.copy()
        category_id = data.get('category')
        if category_id:
            try:
                category = Catogory.objects.get(id=category_id)
            except Catogory.DoesNotExist:
                return Response(
                    {"error": "Catogory not found"}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            data['catogort_id'] = category_id
        # إذا لم يتم إرسال category، لا نغير الفئة ونكمل التعديل
        serializer = JobDetailSerializer(job, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self ,  request):
        jobs = Job.objects.filter(created_by=request.user)
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        category_id = data.get('category')
        if category_id:
            try:
                category = Catogory.objects.get(id=category_id)
            except Catogory.DoesNotExist:
                return Response(
                    {"error": "Catogory not found"}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            data['catogort_id'] = category_id
        else:
            return Response(
                {"error": "Catogory ID is required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        serializer = JobDetailSerializer(data=data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)       