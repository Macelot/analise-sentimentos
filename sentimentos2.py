try:
    from deep_translator import MyMemoryTranslator, GoogleTranslator
    import nltk
    from nltk.corpus import wordnet
except ImportError:
    !pip install -q deep-translator nltk
    from deep_translator import MyMemoryTranslator, GoogleTranslator
    import nltk
    from nltk.corpus import wordnet

nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)
nltk.download('omw-2.0', quiet=True)

# Função para desambiguação de palavras
def get_sense(word, context):
    synsets = wordnet.synsets(word, lang='por')
    if not synsets:
        return None
    best_sense = synsets[0]
    max_overlap = 0

    for synset in synsets:
        definition = synset.definition().split()
        overlap = len(set(definition).intersection(set(context)))
        if overlap > max_overlap:
            max_overlap = overlap
            best_sense = synset

    return best_sense

# Função para traduzir texto usando deep-translator
def traduzir_texto(texto, dest_lang='pt'):
    target = 'pt-BR' if dest_lang.lower().startswith('pt') else dest_lang
    try:
        traduzido = MyMemoryTranslator(source='en-US', target=target).translate(texto)
        if traduzido:
            return traduzido
    except Exception:
        pass

    try:
        traduzido = GoogleTranslator(source='en', target=dest_lang).translate(texto)
        if traduzido:
            return traduzido
    except Exception as e:
        print("Erro na tradução:", e)

    return texto

# Exemplos de textos em português (altere as frases e palavras para testar)
examples = [
    ("Ele saiu de carro esportivo.", "caroo"),
    ("Ele foi ao clube para buscar água.", "clube")
]

# Processar cada exemplo
for text, word in examples:
    context = text.split()
    sense = get_sense(word, context)
    if sense:
        translated_definition = traduzir_texto(sense.definition(), 'pt')
        print(f"Texto: {text}")
        print(f"Palavra: {word}")
        print(f"Sentido encontrado: {sense.name()}")
        print(f"Definição em inglês: {sense.definition()}")
        print(f"Definição traduzida: {translated_definition}")
        print("\n")
    else:
        print(f"Não foi possível encontrar um sentido para a palavra: {word}")
        print("\n")
