from django.shortcuts import render
from .ml_model import predict_price

def home(request):
    price = None

    if request.method == "POST":
        try:
            area = int(request.POST.get('area', 0))
            bedrooms = int(request.POST.get('bedrooms', 0))
            bathrooms = int(request.POST.get('bathrooms', 0))
            age = int(request.POST.get('age', 0))

            price = predict_price(area, bedrooms, bathrooms, age)

        except ValueError:
            price = None

    return render(request, 'index.html', {
        'price': price,
        'request': request
    })
