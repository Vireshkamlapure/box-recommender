import json
from django.test import TestCase, Client
from django.urls import reverse
from .models import Box, Product

class BoxRecommendationAPITests(TestCase):
    def setUp(self):
        """
        setUp runs automatically before EACH test. 
        It creates a fresh, isolated database of dummy data.
        """
        self.client = Client()
        # 'fulfillment' is the app_name in our urls.py, 'recommend-box' is the view name
        self.url = reverse('fulfillment:recommend-box')

        # 1. Create dummy Boxes
        self.small_box = Box.objects.create(
            name="Small Box", internal_length=100, internal_width=100, internal_height=100,
            max_weight=500, cost=1.00
        )
        self.large_box = Box.objects.create(
            name="Large Box", internal_length=500, internal_width=500, internal_height=500,
            max_weight=5000, cost=5.00
        )

        # 2. Create dummy Products
        self.mug = Product.objects.create(
            name="Mug", length=80, width=80, height=80, weight=200
        )
        self.heavy_anvil = Product.objects.create(
            name="Anvil", length=200, width=200, height=200, weight=10000
        )

    def test_suitable_box_selected_correctly(self):
        """Test that a small, light order gets the cheapest possible box."""
        payload = {
            "items": [{"product_id": self.mug.id, "quantity": 1}]
        }
        
        response = self.client.post(
            self.url, 
            data=json.dumps(payload), 
            content_type='application/json'
        )
        
        # We expect a 200 OK
        self.assertEqual(response.status_code, 200)
        
        data = response.json()
        # The small box should be selected because it's cheaper and fits the mug
        self.assertEqual(data["recommended_box"]["id"], self.small_box.id)
        # Verify the API returned the expected response structure
        self.assertIn("order_id", data)

    def test_no_suitable_box_available(self):
        """Test that an order exceeding our max weight limits returns a 400 error."""
        payload = {
            "items": [{"product_id": self.heavy_anvil.id, "quantity": 1}]
        }
        
        response = self.client.post(
            self.url, 
            data=json.dumps(payload), 
            content_type='application/json'
        )
        
        # We expect a 400 Bad Request because the anvil weighs 10,000g, 
        # but our largest box only holds 5,000g.
        self.assertEqual(response.status_code, 400)
        
        data = response.json()
        self.assertIn("error", data)
        self.assertEqual(data["error"], "No box is large enough or strong enough to hold this order.")

    def test_invalid_product_id_handled_properly(self):
        """Test that requesting a non-existent product fails gracefully."""
        payload = {
            "items": [{"product_id": 9999, "quantity": 1}] # 9999 doesn't exist
        }
        
        response = self.client.post(
            self.url, 
            data=json.dumps(payload), 
            content_type='application/json'
        )
        
        # We expect a 404 Not Found
        self.assertEqual(response.status_code, 404)
        
        data = response.json()
        self.assertIn("not found", data["error"])