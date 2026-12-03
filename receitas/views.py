import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Receita


def receita_para_dict(receita):
    return {
        "id": receita.id,
        "nome": receita.nome,
        "categoria": receita.categoria,
        "tempo_preparo": receita.tempo_preparo,
        "ingredientes": receita.ingredientes,
        "modo_preparo": receita.modo_preparo,
        "favorita": receita.favorita,
    }


def _ler_json(request):
    try:
        dados = json.loads(request.body)
    except json.JSONDecodeError:
        return None
    if not isinstance(dados, dict):
        return None
    return dados


def _validar_tempo(valor):
    if isinstance(valor, bool):
        return None
    try:
        tempo = int(valor)
    except (TypeError, ValueError):
        return None
    if tempo <= 0:
        return None
    return tempo


def _campo_vazio(valor):
    return valor is None or (isinstance(valor, str) and not valor.strip())


@csrf_exempt
def receitas(request):
    if request.method == "GET":
        lista = []
        for receita in Receita.objects.all().order_by("nome"):
            lista.append(receita_para_dict(receita))
        return JsonResponse({"receitas": lista})

    if request.method == "POST":
        dados = _ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["nome", "categoria", "tempo_preparo", "ingredientes", "modo_preparo"]:
            if _campo_vazio(dados.get(campo)):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        tempo = _validar_tempo(dados["tempo_preparo"])
        if tempo is None:
            return JsonResponse(
                {"erro": "O campo tempo_preparo deve ser um número inteiro positivo."},
                status=400,
            )

        favorita = dados.get("favorita", False)
        if not isinstance(favorita, bool):
            return JsonResponse(
                {"erro": "O campo favorita deve ser verdadeiro ou falso."},
                status=400,
            )

        receita = Receita.objects.create(
            nome=str(dados["nome"]).strip(),
            categoria=str(dados["categoria"]).strip(),
            tempo_preparo=tempo,
            ingredientes=str(dados["ingredientes"]).strip(),
            modo_preparo=str(dados["modo_preparo"]).strip(),
            favorita=favorita,
        )
        return JsonResponse(receita_para_dict(receita), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def receita_detalhe(request, id):
    try:
        receita = Receita.objects.get(id=id)
    except Receita.DoesNotExist:
        return JsonResponse({"erro": "Receita não encontrada."}, status=404)

    if request.method == "GET":
        return JsonResponse(receita_para_dict(receita))

    if request.method == "PUT":
        dados = _ler_json(request)
        if dados is None:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        if "nome" in dados:
            if _campo_vazio(dados["nome"]):
                return JsonResponse(
                    {"erro": "O campo nome não pode ficar vazio."}, status=400
                )
            receita.nome = str(dados["nome"]).strip()

        if "categoria" in dados:
            if _campo_vazio(dados["categoria"]):
                return JsonResponse(
                    {"erro": "O campo categoria não pode ficar vazio."}, status=400
                )
            receita.categoria = str(dados["categoria"]).strip()

        if "tempo_preparo" in dados:
            tempo = _validar_tempo(dados["tempo_preparo"])
            if tempo is None:
                return JsonResponse(
                    {"erro": "O campo tempo_preparo deve ser um número inteiro positivo."},
                    status=400,
                )
            receita.tempo_preparo = tempo

        if "ingredientes" in dados:
            if _campo_vazio(dados["ingredientes"]):
                return JsonResponse(
                    {"erro": "O campo ingredientes não pode ficar vazio."}, status=400
                )
            receita.ingredientes = str(dados["ingredientes"]).strip()

        if "modo_preparo" in dados:
            if _campo_vazio(dados["modo_preparo"]):
                return JsonResponse(
                    {"erro": "O campo modo_preparo não pode ficar vazio."}, status=400
                )
            receita.modo_preparo = str(dados["modo_preparo"]).strip()

        if "favorita" in dados:
            if not isinstance(dados["favorita"], bool):
                return JsonResponse(
                    {"erro": "O campo favorita deve ser verdadeiro ou falso."},
                    status=400,
                )
            receita.favorita = dados["favorita"]

        receita.save()
        return JsonResponse(receita_para_dict(receita))

    if request.method == "DELETE":
        receita.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "receitas/index.html")
