docker network create net1
docker build -t srv server/
docker build -t cli client/
docker run -d --name server --network net1 -p 8080:5000 srv
docker run -d --name client --network net1 cli
docker logs client -f
