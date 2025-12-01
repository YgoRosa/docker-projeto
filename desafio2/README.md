🎯 Objetivo
O objetivo deste desafio é demonstrar a persistência de dados de uma aplicação em container, garantindo que as informações sobrevivam mesmo após o container ser destruído e recriado.

🛠️ Solução e Arquitetura
A solução utiliza um aplicativo simples em Python com SQLite e o mecanismo de Volumes Nomeados do Docker.

1. Aplicação (app.py e Dockerfile)
Aplicação: Um script Python (app.py) que se conecta a um banco de dados SQLite salvo no arquivo /data/data.db.

Ação: Toda vez que é executado, o script cria a tabela alunos (se não existir), insere um novo registro aleatório (nome/curso) e imprime a lista completa de alunos.

Isolamento: O Dockerfile empacota o ambiente Python e a aplicação na imagem app-persistente.

2. Mecanismo de Persistência (Docker Volume)
O ponto-chave é a execução do container:

Ponto de Montagem: O diretório interno do container onde o banco de dados (data.db) é salvo é /data.

Volume Nomeado: Na execução, o diretório /data é mapeado para um Volume Nomeado do Docker chamado dados-app (usando a flag -v dados-app:/data).

Comprovação: O Volume dados-app reside no sistema host e é gerenciado pelo Docker, sobrevivendo ao ciclo de vida do container.

🚀 Instruções de Execução
Execute os comandos na pasta do desafio2.

Passo 1: Construir a Imagem
Crie a Imagem Docker a partir do Dockerfile:

Bash

docker build -t app-persistente .
Passo 2: Teste de Persistência (Comprovação)
Para provar que a persistência está funcionando, vamos executar o container três vezes seguidas, usando o mesmo volume, mas garantindo que o container anterior seja removido a cada execução.

Atenção: Se o volume dados-app já existir e tiver dados antigos (de testes anteriores), você pode removê-lo primeiro: docker volume rm dados-app (opcional).

1ª Execução (Cria o Volume e o 1º Aluno)
Bash

# O volume 'dados-app' é criado (se não existir) e mapeado.
# O '--rm' garante que o container seja apagado logo após a execução.
docker run --rm -v dados-app:/data app-persistente
Saída Esperada:

Alunos: [(1, 'Nome_A', 'Curso_A')] 
(O aluno 1 é criado.)

2ª Execução (Comprova a Persistência e Adiciona o 2º Aluno)
Execute o mesmo comando. O Docker usará o Volume dados-app existente, onde o data.db já está salvo.

Bash

docker run --rm -v dados-app:/data app-persistente
Saída Esperada:

Alunos: [(1, 'Nome_A', 'Curso_A'), (2, 'Nome_B', 'Curso_B')]
(O aluno 2 é adicionado. A presença do Aluno 1 prova que o Volume funcionou.)

3ª Execução (Comprovação Definitiva)
Execute novamente para ver o terceiro aluno ser adicionado aos dados já existentes.

Bash

docker run --rm -v dados-app:/data app-persistente
Saída Esperada:

Alunos: [(1, 'Nome_A', 'Curso_A'), (2, 'Nome_B', 'Curso_B'), (3, 'Nome_C', 'Curso_C')]