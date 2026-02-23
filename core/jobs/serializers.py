from .models import Catogory, Job
from rest_framework import serializers

class CatogorySerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    get_title = lambda self, obj: obj.name if obj.name else None
    class Meta:
        model = Catogory
        fields = ['id', 'title']


class JobSerializer(serializers.ModelSerializer):
    created_at_formatted = serializers.SerializerMethodField()
    catogort_id = serializers.PrimaryKeyRelatedField(
        queryset=Catogory.objects.all(), source='catogort', write_only=True, required=False, allow_null=True
    )
    class Meta:
        model = Job
        fields = [
            'id',
            'catogort_id',
            'title',
            'position_salary',
            'position_location',
            'company_name',
            'company_email',
            'company_website',
            'created_at_formatted',
        ]   

    def get_created_at_formatted(self, obj):
        return obj.created_at.strftime('%Y-%m-%d ') if obj.created_at else None
        
class JobDetailSerializer(serializers.ModelSerializer):
    catogort = CatogorySerializer(read_only=True)
    catogort_id = serializers.PrimaryKeyRelatedField(
        queryset=Catogory.objects.all(), source='catogort', write_only=True
    )
    created_at_formatted = serializers.SerializerMethodField()
    def get_created_at_formatted(self, obj):
        return obj.created_at.strftime('%Y-%m-%d ') if obj.created_at else None
    class Meta:
        model = Job
        fields = [
            'id',
            'catogort',
            'catogort_id',
            'title',
            'description',
            'position_salary',
            'position_location',
            'company_name',
            'company_location',
            'company_email',
            'company_website',
            'created_at_formatted',
            'updated_at',
        ]        