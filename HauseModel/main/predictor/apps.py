from django.apps import AppConfig

import joblib
import os


class PredictorConfig(AppConfig):
    name = 'predictor'



class PredictorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'predictor'

    encoder = None
    scaler = None
    model = None

    def ready(self):
        base_dir = os.path.join(os.path.dirname(__file__), 'ML_Model')

        PredictorConfig.encoder = joblib.load(
            os.path.join(base_dir, 'address_encoder.pkl')
        )
        PredictorConfig.scaler = joblib.load(
            os.path.join(base_dir, 'scaler.pkl')
        )
        PredictorConfig.model = joblib.load(
            os.path.join(base_dir, 'linear_model.pkl')
        )

        print("ML MODELS LOADED")