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

    def test_holdout(self):
        self.assertEqual(model['train'] + model['test'], model['n'])
        self.assertLess(model['scores'][1][0], model['scores'][0][0])
        self.assertAlmostEqual(sum(model['importance']), 1)

    def test_sample(self):
        result = self.client.post('/api/predict', json=HOME)
        self.assertEqual(result.json['monthly_rent_inr'], 65200)
        self.assertEqual(predict(model, dict(HOME, locality='Virar West')), 12500)

    def test_localities(self):
        self.assertEqual(len(model['cities']), 97)
        for city in model['cities']:
            self.assertGreater(predict(model, dict(HOME, locality=city)), 0)

