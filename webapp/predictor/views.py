from django.shortcuts import render
import joblib

# Load model and encoders
model = joblib.load('../model.pkl')
geo_encoder = joblib.load('../geo_encoder.pkl')
gender_encoder = joblib.load('../gender_encoder.pkl')

def home(request):
    if request.method == 'POST':

        credit = int(request.POST['credit'])
        geo = request.POST['geo']
        gender = request.POST['gender']
        age = int(request.POST['age'])
        tenure = int(request.POST['tenure'])
        balance = float(request.POST['balance'])
        products = int(request.POST['products'])
        card = int(request.POST['card'])
        active = int(request.POST['active'])
        salary = float(request.POST['salary'])

        # Encode categorical values
        geo = geo_encoder.transform([geo])[0]
        gender = gender_encoder.transform([gender])[0]

        prediction = model.predict([[credit, geo, gender, age, tenure,
                                     balance, products, card, active, salary]])

        if prediction[0] == 1:
            result = "Customer will EXIT ❌"
        else:
            result = "Customer will STAY ✅"

        return render(request, 'index.html', {'result': result})

    return render(request, 'index.html')
