"""Portable inference for the exporrteed scikit-learn regression forest"""

import math
from struct import pack, unpack

LIMITS = {'area': (100, 9500), 'bhk':(1,5), 'bathrooms': (1,4), 'floor': (0,77)}


def validate_home(model,home):
    if not isinstance(home, dict):
        raise ValueError('Expected an object containing six property details.')
    for key, (low,high) in LIMITS.items():
        if type(home.get(key)) is not int or not low <= home[key] <= high:
            raise ValueError(f'{key} must be a whole number from {low} to {high}.')
    if home.get('locality') not in model['cities'] or home.get('furnishing') not in model['furn']:
        raise ValueError('choose a supported locality and furnishing')

def make_features(model,home):
    validate_home(model, home)
    rate = model['rates'][model['cities'].index(home['locality'])]
    values = [math.log(home['area']), home['bhk'],home['bathrooms'], home['floor'],rate,
              *[int(home['furnishing'] == level) for level in model['furn']]]
    # sklearn evaluates the threshold against float32 input features.
    features = unpack('8f', pack('8f', *values))
    return features

def predict(model, home):
    features = make_features(model, home)
    total = 0
    for node in model['trees']:
        while isinstance(node, list):
            column, threshold, left, right = node
            node = left if features[column] <= threshold else right
        total += node
    return 100 * math.floor(math.exp(total / len(model['trees'])) / 100 + .5)
    