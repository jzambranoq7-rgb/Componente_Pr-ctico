from django.shortcuts import render

def calculos(request):
    resultado = None
    if request.method == "POST":
        datos = request.POST.get('numeros')
        if datos:
            try:
                numeros = list(map(int, datos.split()))
                resultado = {
                    'Numeros': numeros,
                    'Suma': sum(numeros),
                    'Promedio': sum(numeros) / len(numeros),
                    'Mayor': max(numeros),
                    'Menor': min(numeros),
                    'Pares': list(filter(lambda x: x % 2 == 0, numeros)),
                    'Impares': list(filter(lambda x: x % 2 != 0, numeros)),
                    'Cuadrados': list(map(lambda x: x ** 2, numeros)),
                    'MayoresA10': list(filter(lambda x: x > 10, numeros))
                }
            except ValueError:
                resultado = None

    
    return render(request, 'base.html', {'resultado': resultado})