# import requests
# from django.shortcuts import render

# def weather_api(req):
#     # 1. Get the city name from the search input manually typed by user.
#     # If no city is searched yet, it defaults to 'Hyderabad'.
#     city = req.GET.get('city', 'Hyderabad')
    
#     # 2. Inject the dynamic city variable into the API URL string
#     api_key = "PASTE_YOUR_WEATHERAPI_KEY_HERE" 
#     url = f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=no'
    
#     response = requests.get(url)
#     weather_data = response.json()
    
#     # 3. If the API returns an error (e.g., city typed incorrectly), handle it gracefully
#     if 'error' in weather_data:
#         context = {'error': weather_data['error']['message']}
#     else:
#         context = {'weather': weather_data}
        
#     return render(req, 'home.html', context)



import requests
from django.shortcuts import render
from .models import Student, WeatherData

def home(request):
    # --- Part 1: Handle Student Registration (POST) ---
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        course = request.POST.get("course")
        city = request.POST.get("city")
        fees = request.POST.get("fees")
        
        Student.objects.create(
            name=name, age=age, email=email, 
            course=course, city=city, fees=fees
        )

    # --- Part 2: Handle Weather API Tracking (GET) ---
    city_search = request.GET.get('weather_city', 'Hyderabad')
    api_key = "dcedcc506b0d4d5db60130319260707"
    url = f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city_search}&aqi=no'
    
    weather_context = None
    error_message = None

    try:
        response = requests.get(url)
        weather_data = response.json()

        if 'error' in weather_data:
            error_message = weather_data['error']['message']
        else:
            # Save the weather API call data inside MySQL automatically
            WeatherData.objects.create(
                city_name=weather_data['location']['name'],
                region=weather_data['location']['region'],
                country=weather_data['location']['country'],
                temperature_c=weather_data['current']['temp_c'],
                condition_text=weather_data['current']['condition']['text'],
                condition_icon=weather_data['current']['condition']['icon'],
                wind_kph=weather_data['current']['wind_kph'],
                humidity=weather_data['current']['humidity'],
                feelslike_c=weather_data['current']['feelslike_c'],
                uv_index=weather_data['current']['uv']
            )
            weather_context = weather_data
    except Exception as e:
        error_message = "Could not connect to the Weather API service."

    # --- Part 3: Gather Database Collections ---
    students = Student.objects.all()
    # Get the 5 most recent weather log checks from MySQL
    weather_history = WeatherData.objects.all().order_by('-searched_at')[:5]

    context = {
        'students': students,
        'weather': weather_context,
        'weather_history': weather_history,
        'error': error_message
    }

    return render(request, "home.html", context)