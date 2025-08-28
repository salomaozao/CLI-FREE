import google.generativeai as genai

# Coloque sua chave de API aqui
genai.configure(api_key="AIzaSyA5rUDJQscwavVs5IcbWwWrCbnid-_oWW8")

# Inicializa o modelo
model = genai.GenerativeModel('gemini-1.5-flash')

while True:
    pergunta = input("Pergunta: ")
    # Envia uma mensagem para a IA e obtém a resposta
    response = model.generate_content(pergunta)

    # Imprime a resposta
    print(response.text)
