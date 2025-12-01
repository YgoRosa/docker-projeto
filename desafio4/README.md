# Desafio 4 — Microsserviços Independentes

Objetivo: criar dois microsserviços separados que se comunicam via HTTP.

## O que foi feito
- Serviço A retorna uma lista de usuários.
- Serviço B consome o serviço A e monta uma resposta própria.
- Cada serviço tem seu próprio Dockerfile.
- Ambos rodam em containers separados na mesma rede.

## Como rodar
Crie uma rede:
docker network create msnet

Suba os serviços:
docker build -t serviceA serviceA/
docker build -t serviceB serviceB/

docker run -d --network msnet --name serviceA -p 5000:5000 servicea
docker run -d --network msnet --name serviceB -p 5001:5000 serviceb
## Teste
Serviço A:
http://localhost:5000/users

Serviço B:
http://localhost:5001/info

## Arquitetura
- Serviço A → dados brutos
- Serviço B → consome A e adiciona informação extra  
Totalmente independente.