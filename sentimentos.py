

try:
    from deep_translator import MyMemoryTranslator, GoogleTranslator
    import nltk
    from nltk.sentiment.vader import SentimentIntensityAnalyzer
except ImportError:
    !pip install -q deep-translator nltk
    from deep_translator import MyMemoryTranslator, GoogleTranslator
    import nltk
    from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Garantir que o vader_lexicon está instalado
nltk.download('vader_lexicon', quiet=True)

# Inicializar o analisador de sentimentos VADER
analyzer = SentimentIntensityAnalyzer()

# Textos de exemplo em português (altere as palavras aqui para retestar)
texts = [
    "Eu estou muito tempo disponível hoje, mas estou apavorado, pois acho que falte tempo amanhã para fazer tudo.",
    "A professora cobrou com muita raiva mais pontualidade na entrega de atividades"
]

def traduzir_texto(texto):
    # Tenta primeiro o MyMemoryTranslator
    try:
        traduzido = MyMemoryTranslator(source="pt-BR", target="en-US").translate(texto)
        if traduzido:
            return traduzido
    except Exception as e_mm:
        print("Aviso MyMemoryTranslator:", e_mm)

    # Fallback para GoogleTranslator (retorna str diretamente, sem .text)
    try:
        traduzido = GoogleTranslator(source="pt", target="en").translate(texto)
        return traduzido
    except Exception as e_gt:
        print("Erro na tradução:", e_gt)
        return None

# Traduzir os textos para inglês e analisar os sentimentos
for text in texts:
    translated_text = traduzir_texto(text)
    if translated_text:
        sentiment = analyzer.polarity_scores(translated_text)

        print(f"Texto original: {text}")
        print(f"Texto traduzido: {translated_text}")
        print(f"Polaridade: {sentiment['compound']}")
        print(f"Positivo: {sentiment['pos']}")
        print(f"Negativo: {sentiment['neg']}")
        print(f"Neutro: {sentiment['neu']}")
        print("\n")
    else:
        print(f"Não foi possível traduzir o texto: {text}")
