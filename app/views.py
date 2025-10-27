from django.http import HttpResponse, HttpResponseBadRequest

def lista_posts(request):
    return HttpResponse("Lista de posts do blog")

def post(request, ano, mes, slug):
    ano = int(ano)
    mes = int(mes)
    
    if ano < 2000 or ano > 2030:
        return HttpResponseBadRequest("Ano inválido. Deve ser entre 2000 e 2030.")
    
    if mes < 1 or mes > 12:
        return HttpResponseBadRequest("Mês inválido. Deve ser entre 01 e 12.")
    
    return HttpResponse(f"Exibindo post: {slug} ({ano}-{mes:02d})")
