#!/usr/bin/env bash
set -euo pipefail

export DOCKER_USER_PATH="docker.io/4techcameroun"
export VERSION_TAG="v1"

IMAGE_NAME="ca1_noumsi_marc"
IMAGE="${DOCKER_USER_PATH}/${IMAGE_NAME}:${VERSION_TAG}"

docker build --tag "$IMAGE" .
docker push "$IMAGE"
