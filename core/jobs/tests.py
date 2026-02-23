
from django.test import TestCase
from .models import Job, Catogory
from .serializers import JobSerializer
from datetime import datetime

class JobSerializerTest(TestCase):
	def test_created_at_formatted(self):
		cat = Catogory.objects.create(name="Test Cat")
		job = Job.objects.create(
			title="Test Job",
			position_salary=1000,
			position_location="Remote",
			company_name="Test Co",
			catogort=cat,
			created_at=datetime(2024, 2, 23, 12, 34, 56)
		)
		serializer = JobSerializer(job)
		self.assertEqual(serializer.data['created_at_formatted'], '2024-02-23 12:34:56')
