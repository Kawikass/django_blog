from django.shortcuts import render

def index(request):
    context = {
        "title": "Мой учебный блог",
        "description": "Первые шаги в Джанго: Маршруты, шаблоны и контекст",
        "post_count": 3,
        "author": {
            "name": "Роман Одинцов",
            "role": "Студент"
        },
        "tags": ["Django", "Python", "Обучение"],
    }
    return render(request, "blog/index.html",context)

def about(request):
    context = {
        "project_name": "Django Blog учебный ",
        "author_name": "Роман Одинцов",
        "technologies": {
            "backend": "Python + Django",
            "config": "Django-environ",
            "templates": "Django Template Launguage",
        },
        "goals": ["Освоить маршруты", "Научиться работать с render", "Подключить .env"],
    }
    return render(request, "blog/about.html", context)