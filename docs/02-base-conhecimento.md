# Base de Conhecimento

## Objetivo

Fornecer informações organizadas para orientar as respostas do assistente e reduzir a geração de informações incorretas.

## Estrutura

A base de conhecimento foi desenvolvida utilizando arquivos JSON.

### plataforma.json

Contém informações sobre:

- Descrição da plataforma.
- Público-alvo.
- Funcionalidades disponíveis.
- Tipos de eventos atendidos.
- Informações comerciais.
- Dados necessários para solicitar um orçamento.

### faq.json

Contém perguntas frequentes e suas respectivas respostas, abordando inscrições, credenciamento, certificados, preços e orçamentos.

## Funcionamento

O módulo knowledge.py realiza a leitura dos arquivos JSON e disponibiliza seu conteúdo para o agente.

As informações são adicionadas ao contexto enviado ao modelo de linguagem, permitindo que as respostas sejam fundamentadas na base de conhecimento.

## Privacidade

Todos os dados utilizados são demonstrativos. Nenhuma informação confidencial ou comercial de empresas reais foi utilizada.

## Melhorias futuras

- Integração com banco de dados.
- Atualização dinâmica das informações.
- Implementação de RAG para bases de conhecimento maiores.