import unittest
from app import app, model
from predictor import predict

HOME = dict(locality='Andheri West', area=850, bhk=2, bathrooms=2, floor=5, furnishing='Semi-Furnished')


class RentWiseTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_assets(self):
        for path in ['/', '/static/app.js', '/static/styles.css', '/static/model.json']:
            with self.client.get(path) as response:
                self.assertEqual(response.status_code, 200)

    def test_health(self):
        self.assertEqual(self.client.get('/health').json['records'], 13581)

