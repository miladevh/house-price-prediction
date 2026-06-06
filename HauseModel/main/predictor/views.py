from django.shortcuts import render

# Create your views here.

import pandas as pd
from django.shortcuts import render
from .forms import HousePriceForm
from .apps import PredictorConfig

def predict_price_view(request):
    price = None

    if request.method == 'POST':
        form = HousePriceForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            df = pd.DataFrame([{
                'Area': data['Area'],
                'Room': data['Room'],
                'Parking': int(data['Parking']),
                'Warehouse': int(data['Warehouse']),
                'Elevator': int(data['Elevator']),
                'Address': data['Address'],
            }])

            encoder = PredictorConfig.encoder
            scaler = PredictorConfig.scaler
            model = PredictorConfig.model

            df_encoded = encoder.transform(df)
            df_scaled = scaler.transform(df_encoded)

            price = model.predict(df_scaled)[0]

    else:
        form = HousePriceForm()

    return render(
        request,
        'predict.html',
        {
            'form': form,
            'price': price
        }
    )
