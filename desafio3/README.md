# Desafio 3 — Docker Compose (web + db + cache)

Objetivo: orquestrar três serviços que se comunicam entre si.

## O que foi feito
- Serviço web em Flask.
- Banco PostgreSQL.
- Cache Redis.
- Tudo configurado via docker-compose com rede interna e depends_on.

## Como rodar
docker compose up --build

A aplicação web sobe na porta **8080**.

## Teste
Acesse:
http://localhost:8080

A página mostra:
- Quantas visitas foram registradas no Redis.
- Timestamp do banco PostgreSQL.

## Arquitetura
- **web** chama Redis e PostgreSQL diretamente.
- **db** recebe conexão padrão do Flask.
- **cache** é o Redis.
- Rede interna criada automaticamente pelo Compose.

Nada externo além da porta 8080.