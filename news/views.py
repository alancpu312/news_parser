from django.shortcuts import render
from .parser import parse_news
from .models import SearchHistory


def home(request):
    news = []
    error = None

    if request.method == "POST":
        url = request.POST.get("url", "").strip()
        keywords_input = request.POST.get("keywords", "").strip()

        if not url:
            error = "Введите URL"

        elif not keywords_input:
            error = "Введите ключевые слова"

        else:
            keywords = [word.strip() for word in keywords_input.split(",")]

            try:
                news = parse_news(keywords, url)

                if not news:
                    error = "Новости не найдены"

                SearchHistory.objects.create(
                    url=url,
                    keywords=keywords_input,
                    results="\n".join(news) if news else "Нет результатов"
                )

            except Exception:
                error = "Ошибка подключения или неправильный URL"

    history = SearchHistory.objects.order_by('-created_at')[:5]

    return render(request, 'news/home.html', {
        'news': news,
        'error': error,
        'history': history
    })