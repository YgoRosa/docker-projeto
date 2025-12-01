# Desafio 5 — Microsserviços com API Gateway

Objetivo: criar dois microsserviços e um gateway unificando as rotas.

## O que foi feito
- Serviço de usuários.
- Serviço de pedidos.
- Gateway central que expõe /users e /orders.
- Tudo orquestrado pelo docker-compose.

## Como rodar
docker compose up --build

O gateway sobe na porta **8080**.

## Teste
Usuários (via gateway):
http://localhost:8080/users


Pedidos (via gateway):
http://localhost:8080/orders


## Arquitetura
- **users** e **orders** não são expostos ao host.
- O gateway faz chamadas internas para:
  - http://users:5000/users
  - http://orders:5000/orders
- Ponto de entrada único: o gateway.

Direto e funcional.