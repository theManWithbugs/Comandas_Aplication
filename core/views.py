import os
from django.http import JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def formatar_linha(texto, largura=32):
    """
    Quebra o texto automaticamente respeitando a largura da impressora térmica (POS-58).
    """
    linhas = []
    for palavra in texto.split():
        if not linhas:
            linhas.append(palavra)
        elif len(linhas[-1]) + len(palavra) + 1 <= largura:
            linhas[-1] += ' ' + palavra
        else:
            linhas.append(palavra)
    # Preenche cada linha até a largura total
    linhas = [linha.ljust(largura) for linha in linhas]
    return '\n'.join(linhas)


def imprimir(request):
    texto = request.GET.get("texto", "").strip()
    if not texto:
        return JsonResponse({"status": "erro", "mensagem": "Nenhum texto informado."})

    try:
        arquivo = "comanda.txt"
        with open(arquivo, "wb") as f:
            # Fonte pequena e espaçamento reduzido
            f.write(b'\x1B\x4D\x01')  # Fonte pequena
            f.write(b'\x1B\x33\x08')  # Reduz espaçamento entre linhas

            # Texto formatado
            f.write(formatar_linha(texto).encode('utf-8') + b'\n')

            # Avanço de papel e corte
            f.write(b'\n\n\n')
            f.write(b'\x1D\x56\x00')  # Corte total

        # Envia para impressão via Notepad
        os.system(f'notepad /p "{arquivo}"')

        msg = "Impressão enviada!"
    except Exception as e:
        msg = f"Erro ao imprimir: {e}"

    return JsonResponse({"status": "ok", "mensagem": msg})
