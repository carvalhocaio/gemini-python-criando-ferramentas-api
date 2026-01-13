# Gemini Python - criando ferramentas com a API

Projeto de estudo que demonstra como criar pequenas ferramentas com a API do Google Gemini usando Python. Os scripts cobrem geracao de texto, classificacao, analise de sentimentos, selecao de modelos por limite de tokens e estimativa de custos.

## Tecnologias usadas

- **Python 3.12+**: base do projeto.
- **google-generativeai**: SDK oficial para acessar os modelos Gemini.
- **python-dotenv**: carrega variaveis de ambiente a partir de um arquivo `.env`.
- **Gemini 2.5 Flash / Pro**: modelos usados nos exemplos.

## Como executar

### 1) Requisitos

- Python 3.12+ instalado
- Chave da API Gemini (variavel `GEMINI_API_KEY`)

### 2) Instalar dependencias

Opcao A (pip):

```bash
python -m venv .venv
. .venv/bin/activate
pip install -U pip
pip install .
```

Opcao B (uv):

```bash
uv sync
```

### 3) Configurar a chave da API

Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_aqui
```

### 4) Rodar os exemplos

```bash
python main.py
python categorizador.py
python analisador_sentimentos.py
python selecionador_modelo.py
python contador_token.py
```

## O que cada script faz

- `main.py`: gera uma lista de produtos com uma breve descricao usando um prompt de sistema.
- `categorizador.py`: classifica um produto em categorias predefinidas (entrada via terminal).
- `analisador_sentimentos.py`: resume avaliacoes e aponta sentimento geral, pontos fortes e fracos. Espera arquivos `dados/avaliacoes-<produto>.txt` e salva em `dados/resposta-<produto>`.
- `selecionador_modelo.py`: escolhe o modelo com base no limite de tokens e analisa perfis de compra em `dados/perfil_compra.csv`.
- `contador_token.py`: mostra limites de tokens e estima custo por resposta.

## Aplicacoes em casos reais

- **E-commerce e retail**: categorizacao automatica de produtos e enriquecimento de catalogo.
- **Atendimento e suporte**: analise de sentimentos em reviews e tickets para identificar problemas recorrentes.
- **Marketing**: geracao rapida de descricoes e campanhas segmentadas.
- **Financas e planejamento**: estimativa de custo por consulta e roteamento para o modelo mais adequado.
- **BI e CRM**: segmentacao de clientes com base em historico de compras.

## Observacoes

- Ajuste os prompts conforme o seu dominio e regras de negocio.
- Para producao, considere tratamento de erros, log estruturado e validacao de entrada.
