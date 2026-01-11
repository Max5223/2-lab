from django.shortcuts import render, redirect
import datetime

def index(request):
    # Данные для отображения
    popular_destinations = [
        {'name': 'Париж', 'image': 'paris.jpg', 'description': 'Город любви и искусства'},
        {'name': 'Токио', 'image': 'tokyo.jpg', 'description': 'Современность и традиции'},
        {'name': 'Бали', 'image': 'bali.jpg', 'description': 'Тропический рай'},
        {'name': 'Рим', 'image': 'rome.jpg', 'description': 'Вечный город'},
    ]
    
    # Получаем настройки из cookies
    theme = request.COOKIES.get('theme', 'light')
    language = request.COOKIES.get('language', 'ru')
    last_visited = request.COOKIES.get('last_visited', 'Неизвестно')
    
    # Сохраняем текущее посещение в cookie
    response = render(request, 'travel_app/index.html', {
        'destinations': popular_destinations,
        'theme': theme,
        'language': language,
        'last_visited': last_visited,
        'current_time': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    
    # Устанавливаем cookie с текущим временем посещения
    response.set_cookie('last_visited', datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), max_age=30*24*60*60)
    
    return response

def travel_plan(request):
    if request.method == 'POST':
        # Получаем данные из формы
        name = request.POST.get('name')
        destination = request.POST.get('destination')
        travel_type = request.POST.get('travel_type')
        
        # Сохраняем в cookie последний выбор пользователя
        response = redirect('success')
        response.set_cookie('last_destination', destination, max_age=30*24*60*60)
        response.set_cookie('last_travel_type', travel_type, max_age=30*24*60*60)
        response.set_cookie('user_name', name, max_age=30*24*60*60)
        
        return response
    
    # Получаем настройки из cookies
    theme = request.COOKIES.get('theme', 'light')
    
    return render(request, 'travel_app/travel_plan.html', {
        'theme': theme
    })

def success(request):
    # Получаем данные из cookies
    user_name = request.COOKIES.get('user_name', 'Путешественник')
    last_destination = request.COOKIES.get('last_destination', 'Неизвестно')
    theme = request.COOKIES.get('theme', 'light')
    
    destination_names = {
        'paris': 'Париж, Франция',
        'tokyo': 'Токио, Япония',
        'newyork': 'Нью-Йорк, США',
        'bali': 'Бали, Индонезия',
        'rome': 'Рим, Италия',
        'dubai': 'Дубай, ОАЭ',
    }
    
    return render(request, 'travel_app/success.html', {
        'user_name': user_name,
        'destination': destination_names.get(last_destination, last_destination),
        'theme': theme
    })

def settings(request):
    if request.method == 'POST':
        # Получаем настройки из формы
        theme = request.POST.get('theme', 'light')
        language = request.POST.get('language', 'ru')
        
        # Создаем response и устанавливаем cookies
        response = redirect('index')
        response.set_cookie('theme', theme, max_age=30*24*60*60)
        response.set_cookie('language', language, max_age=30*24*60*60)
        
        return response
    
    # Получаем текущие настройки из cookies
    theme = request.COOKIES.get('theme', 'light')
    language = request.COOKIES.get('language', 'ru')
    
    return render(request, 'travel_app/settings.html', {
        'current_theme': theme,
        'current_language': language
    })