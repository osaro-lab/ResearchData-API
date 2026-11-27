from django.test import TestCase
from rest_framework.test import APIClient
from .models import Dataset

class DatasetApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_and_retrieve_dataset(self):
        response = self.client.post("/api/datasets/", {
            "title": "Cell research",
            "description": "Synthetic sample dataset",
            "source": "Demo lab",
            "record_count": 25,
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["title"], "Cell research")
        detail = self.client.get(f"/api/datasets/{response.data['id']}/")
        self.assertEqual(detail.status_code, 200)

    def test_blank_title_is_rejected(self):
        response = self.client.post("/api/datasets/", {
            "title": "   ", "source": "Demo lab", "record_count": 0
        }, format="json")
        self.assertEqual(response.status_code, 400)

    def test_list_datasets(self):
        Dataset.objects.create(title="Dataset A", source="Lab")
        response = self.client.get("/api/datasets/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
