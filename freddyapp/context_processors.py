# Context processor para hacer disponible la cookie del tema en todas las plantillas
def lee_cookie(request):
    theme = request.COOKIES.get('theme', 'light')
    return {'theme': theme}

