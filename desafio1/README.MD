# Desafio 1 — Containers em Rede

Objetivo: fazer dois containers se comunicarem usando uma rede Docker criada manualmente.

## O que foi feito
- Um container roda um servidor Flask.
- Outro container fica fazendo requisições periódicas usando curl.
- Ambos estão na mesma rede Docker e conseguem trocar mensagens sem expor portas internas.

## Como rodar
./run.sh

Isso cria a rede, constrói as imagens e inicia os containers.

## Teste
O container "client" fica chamando "server" de tempos em tempos.  
Para ver os logs:

docker logs client -f
docker logs server -f


## Arquitetura
- Rede criada: `net1`
- Containers:  
  - **server**: Flask ouvindo em 5000  
  - **client**: loop chamando `curl http://server:5000`