import json
import os
from pathlib import Path

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .ml.preprocess import preprocess_input

import joblib


def status(request):
    """Simple health check endpoint."""
    return JsonResponse({
        'status': 'ok',
        'message': 'Titanic Survival Prediction API is running',
        'endpoints': {
            'predict': '/predict/ (POST)',
        }
    })

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / 'ml' / 'model.pkl'

_model_bundle = None


def load_model():
    global _model_bundle
    if _model_bundle is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")
        _model_bundle = joblib.load(MODEL_PATH)
    return _model_bundle


@csrf_exempt
def predict_survival(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST method allowed.'}, status=405)

    try:
        body = request.body.decode('utf-8')
        payload = json.loads(body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON.'}, status=400)

    try:
        bundle = load_model()
        model = bundle['model']
        scaler = bundle.get('scaler')
        feature_cols = bundle['feature_cols']

        X = preprocess_input(payload, feature_cols)

        if scaler is not None:
            X = scaler.transform(X)

        proba = model.predict_proba(X)[0, 1]
        pred = int(model.predict(X)[0])

        return JsonResponse({
            'survived': bool(pred),
            'probability': float(proba),
        })
    except FileNotFoundError as e:
        return JsonResponse({'error': str(e)}, status=500)
    except Exception as e:
        return JsonResponse({'error': 'Prediction failed', 'details': str(e)}, status=500)
