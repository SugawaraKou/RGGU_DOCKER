#!/bin/bash

git pull

docker kill docker_test
docker rm docker_test
docker rmi docker_test_img

docker build -t docker_test_img .
docker run -d --restart=always -p 8000:8000 --name docker_test docker_test_img



