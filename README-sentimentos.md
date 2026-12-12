# Análise de Sentimentos em Português com Tradução Automática

## 📚 Sobre o Projeto

Este projeto foi desenvolvido como parte de um **curso de Processamento de Linguagem Natural (PLN)** que estou realizando. O objetivo é demonstrar, de forma prática, como contornar uma limitação comum dos analisadores de sentimento: a maioria dos modelos disponíveis foi treinada predominantemente em inglês.

A solução implementada consiste em **traduzir automaticamente textos em português para o inglês** antes de aplicar a análise de sentimento com o **VADER** (Valence Aware Dictionary and sEntiment Reasoner), biblioteca da NLTK amplamente utilizada na comunidade de PLN.

## 🎯 Objetivo

- Traduzir textos em português (pt-BR) para inglês (en-US) usando APIs gratuitas;
- Aplicar análise de polaridade (positivo, negativo, neutro e composto) com o VADER;
- Demonstrar uma arquitetura com **fallback entre tradutores** para aumentar a robustez da aplicação.

## 🛠️ Tecnologias Utilizadas

| Biblioteca | Função |
|------------|--------|
| [`deep-translator`](https://pypi.org/project/deep-translator/) | Tradução via `MyMemoryTranslator` e `GoogleTranslator` |
| [`nltk`](https://www.nltk.org/) | Toolkit de PLN em Python |
| `nltk.sentiment.vader` | Analisador de sentimento baseado em léxico |

## ⚙️ Como Funciona

1. **Tradução com fallback**: o script tenta primeiro o `MyMemoryTranslator` (gratuito e sem chave de API) e, caso falhe, utiliza o `GoogleTranslator` como alternativa.
2. **Análise de sentimento**: o texto traduzido é processado pelo `SentimentIntensityAnalyzer`, que retorna quatro métricas:
   - `compound`: pontuação agregada normalizada entre -1 (muito negativo) e +1 (muito positivo);
   - `pos`, `neg`, `neu`: proporções de cada polaridade.
3. **Saída**: para cada texto, são exibidos o original, a tradução, a polaridade composta e as proporções.

## 🚀 Como Executar

### Pré-requisitos

    pip install deep-translator nltk

### Execução

    python analise_sentimentos.py

> O script já cuida automaticamente da instalação das dependências e do download do léxico `vader_lexicon` na primeira execução.

## 🧪 Exemplo de Saída

    Texto original: Eu estou muito tempo disponível hoje, mas estou apavorado, pois acho que falte tempo amanhã para fazer tudo.
    Texto traduzido: I have a lot of time available today, but I'm terrified, because I think I'll run out of time tomorrow to do everything.
    Polaridade: -0.5267
    Positivo: 0.0
    Negativo: 0.234
    Neutro: 0.766

## ⚠️ Limitações Conhecidas

- **Perda semântica na tradução**: expressões idiomáticas e nuances culturais podem se perder no processo;
- **Dependência de APIs externas**: o `MyMemoryTranslator` possui limite de caracteres por requisição, e o `GoogleTranslator` pode sofrer bloqueios temporários;
- **Viés do modelo**: o VADER foi treinado em redes sociais em inglês, portanto pode não capturar bem regionalismos brasileiros.

## 💡 Possíveis Melhorias

- Utilizar modelos de PLN específicos para português (ex.: `pysentimiento`, BERTimbau);
- Adicionar análise em lote com controle de taxa (rate limiting);
- Persistir resultados em CSV ou banco de dados para análises posteriores;
- Criar uma interface simples com `streamlit` ou `gradio`.

## 👨‍🎓 Contexto Educacional

Este código faz parte das atividades práticas do curso de **Processamento de Linguagem Natural** que estou cursando, com foco em:
- Pipelines de pré-processamento textual;
- Integração de bibliotecas de PLN;
- Tratamento de erros e resiliência em APIs externas.

## 📄 Licença

Projeto de uso educacional, livre para estudo e adaptação.