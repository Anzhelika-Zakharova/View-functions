from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.

def request_info(request):
    request_method = request.method
    request_path = request.path
    ip_address = request.META['REMOTE_ADDR']
    agent = request.META['HTTP_USER_AGENT']
    user_name = request.GET.get('name')
    user_age = request.GET.get('age')
    user = {"name": user_name, "age": user_age}
    return HttpResponse(f'1.Метод запроса: {request_method}<br>2.Путь запроса: {request_path}<br>3.IP-адрес: {ip_address}<br>4.Пользовательский агент: {agent}<br>5.{user}')

def user_profile(request,username,post_id):
    return HttpResponse(f"Профиль пользователя {username}. Вы просматриваете пост№{post_id}")

def greet(request,name="Гость", message="Добро пожаловать!"):
    return HttpResponse(f"Привет, {name}! {message}")