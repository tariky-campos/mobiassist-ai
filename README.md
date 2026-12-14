# MobiAssist — Assistente Virtual com Inteligência Artificial

## Sobre o projeto

O MobiAssist é um assistente virtual de atendimento comercial para uma plataforma demonstrativa de gerenciamento de eventos.

Desenvolvido como parte de um desafio prático da DIO, o projeto explora conceitos de inteligência artificial generativa, Small Language Models (SLMs), engenharia de prompt e bases de conhecimento.

## Funcionalidades

- Atendimento comercial inteligente.
- Respostas fundamentadas em uma base de conhecimento.
- Identificação das necessidades dos clientes.
- Orientação para solicitação de orçamentos.
- Histórico de conversa.
- Tratamento de perguntas fora do contexto.
- Execução local do modelo de linguagem.

## Tecnologias utilizadas

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B
- JSON
- Requests
- Git e GitHub

## Arquitetura

O usuário interage com a interface Streamlit, que encaminha sua mensagem ao agente Python.

O agente carrega a base de conhecimento, reúne as instruções do System Prompt e o histórico da conversa e envia essas informações ao modelo de linguagem executado pelo Ollama.

A resposta gerada é apresentada na interface.

## Estrutura do projeto

```text
mobiassist-ai/
├── data/
│   ├── plataforma.json
│   └── faq.json
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
├── src/
│   ├── app.py
│   ├── agent.py
│   └── knowledge.py
├── assets/
│   └── screenshots/
├── requirements.txt
├── .gitignore
└── README.md
```

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/tariky-campos/mobiassist-ai.git
cd mobiassist-ai
```

### 2. Criar o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Instalar o Ollama no macOS

```bash
brew install ollama
brew services start ollama
```

### 5. Baixar o modelo

```bash
ollama pull qwen2.5:3b
```

### 6. Executar a aplicação

```bash
streamlit run src/app.py
```

A aplicação estará disponível em http://localhost:8501.

## Avaliação e resultados

Após o aprimoramento do System Prompt, foram realizados dez testes manuais.

| Indicador | Resultado |
|---|---:|
| Testes realizados | 10 |
| Testes aprovados | 10 |
| Testes reprovados | 0 |
| Taxa de aprovação | 100% |

Os testes avaliaram o atendimento comercial, a utilização da base de conhecimento, o tratamento de informações desconhecidas e o comportamento diante de tentativas de manipulação.

Os resultados são limitados aos cenários avaliados.

## Demonstração

![Interface do MobiAssist](assets/screenshots/mobiassist.png)

## Documentação

- [Documentação do agente](docs/01-documentacao-agente.md)
- [Base de conhecimento](docs/02-base-conhecimento.md)
- [Engenharia de prompt](docs/03-prompts.md)
- [Avaliação e métricas](docs/04-metricas.md)
- [Pitch](docs/05-pitch.md)

## Melhorias futuras

- Implementação de RAG.
- Integração com banco de dados.
- Atendimento comercial por e-mail.
- Gerenciamento de follow-ups.
- Geração de propostas comerciais.
- Avaliação automatizada das respostas.

## Considerações

Este projeto possui finalidade educacional e utiliza dados demonstrativos. Não representa uma integração oficial com plataformas comerciais.

## Autor

Tariky Rodrigues

Estudante de Ciência da Computação — UFV Florestal.