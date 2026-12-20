from django.shortcuts import render

from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "Мой учебный блог",
        "description": "Первые шаги в Джанго: Маршруты, шаблоны и контекст",
        "post_count": 3,
        "author": {
            "name": "Роман Одинцов",
            "role": "Студент",
        },
        "tags": ["Django", "Python", "Обучение"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "title": "О проекте",
        "project_name": "Django Blog учебный",
        "author_name": "Роман Одинцов",
        "technologies": {
            "backend": "Python + Django",
            "config": "Django-environ",
            "templates": "Django Template Language",
        },
        "goals": ["Освоить маршруты", "Научиться работать с render", "Подключить .env"],
        # Статус проекта для ветвления {% if/elif/else %} на странице /about/:
        # "draft" -> badge--closed, "beta" -> badge--mid, "open" -> badge--open
        "status": "beta",
    }
    return render(request, "blog/about.html", context)


def post_list(request):
    # В ленту попадают только опубликованные записи (18 из 20)
    posts = [post for post in POSTS if post["is_published"]]
    context = {
        "title": "Публикации блога",
        "categories": CATEGORIES,
        "posts": posts,
    }
    return render(request, "blog/post_list.html", context)
