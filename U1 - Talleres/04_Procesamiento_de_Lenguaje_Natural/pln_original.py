"""Reproducción del código visible en el video (12:00-16:50), sin emojis en consola.

Se conserva deliberadamente la limitación de 'sin embargo': split() lo separa.
"""
palabras_positivas = [
    'feliz','alegre','contento','excelente','increíble','genial',
    'encantó','encanta','bueno','buena','maravilloso','divertido',
    'divertida','amo','amé','recomiendo','espectacular','bien'
]
palabras_negativas = [
    'triste','mal','malo','mala','pésimo','horrible','aburrido',
    'aburrida','decepcionante','odio','odié','feo','fea',
    'terrible','deprimido','deprimida','enojado','enojada'
]
conectores_de_contraste = ['pero','aunque','sin embargo']

def tokenizar(texto):
    texto=texto.lower()
    for signo in ['.',',','!','¡','?','¿']:
        texto=texto.replace(signo,'')
    return texto.split()

def analizar_sentimiento(texto):
    tokens=tokenizar(texto)
    puntaje=0
    encontro_conector=False
    for i,palabra in enumerate(tokens):
        if palabra in conectores_de_contraste:
            encontro_conector=True
            continue
        if palabra in palabras_positivas:
            puntaje+=2 if encontro_conector else 1
        elif palabra in palabras_negativas:
            puntaje-=2 if encontro_conector else 1
    if puntaje>0:return 'POSITIVO',puntaje
    elif puntaje<0:return 'NEGATIVO',puntaje
    else:return 'NEUTRAL',puntaje

if __name__=='__main__':
    print('=== Analizador de Sentimientos ===')
    print("Escribe una frase; escribe 'salir' para terminar.")
    while True:
        try:texto_usuario=input('Escribe tu texto: ')
        except EOFError:break
        if texto_usuario.lower()=='salir':
            print('¡Gracias por probar el analizador!');break
        resultado,puntaje=analizar_sentimiento(texto_usuario)
        print(f'Resultado: {resultado} (puntaje: {puntaje})')
