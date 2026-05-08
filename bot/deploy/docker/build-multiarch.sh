#!/bin/bash


set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

IMAGE_NAME=${IMAGE_NAME:-vikingbot}
IMAGE_TAG=${IMAGE_TAG:-latest}
DOCKERFILE=${DOCKERFILE:-deploy/docker/Dockerfile}
NO_CACHE=${NO_CACHE:-false}
PLATFORMS=${PLATFORMS:-linux/amd64,linux/arm64}
PUSH=${PUSH:-false}
REGISTRY=${REGISTRY:-}

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Vikingbot ${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

echo -e "${GREEN}[1/6]${NC}  Docker..."
if ! command -v docker &> /dev/null; then
    echo -e "${RED}: Docker ${NC}"
    echo " Docker: https://www.docker.com/get-started"
    exit 1
fi
echo -e "  ${GREEN}${NC} Docker "

echo -e "${GREEN}[2/6]${NC}  Docker Buildx..."
if ! docker buildx version &> /dev/null; then
    echo -e "${RED}: Docker Buildx ${NC}"
    echo " Docker Desktop  Buildx"
    exit 1
fi
echo -e "  ${GREEN}${NC} Docker Buildx "

echo -e "${GREEN}[3/6]${NC}  Dockerfile..."
if [ ! -f "$PROJECT_ROOT/$DOCKERFILE" ]; then
    echo -e "${RED}: Dockerfile ${NC}"
    echo ": $PROJECT_ROOT/$DOCKERFILE"
    exit 1
fi
echo -e "  ${GREEN}${NC} Dockerfile "

echo -e "${GREEN}[4/6]${NC} :"
echo "  : $PROJECT_ROOT"
echo "  Dockerfile: $DOCKERFILE"

if [ -n "$REGISTRY" ]; then
    FULL_IMAGE_NAME="${REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}"
else
    FULL_IMAGE_NAME="${IMAGE_NAME}:${IMAGE_TAG}"
fi

echo "  : ${FULL_IMAGE_NAME}"
echo "  : ${PLATFORMS}"
echo "  : ${NO_CACHE}"
echo "  : ${PUSH}"

if [ "$PUSH" = "true" ] && [ -z "$REGISTRY" ]; then
    echo ""
    echo -e "${YELLOW}  : PUSH=true  REGISTRY${NC}"
    echo -e "   ${NC}"
    PUSH=false
fi

echo -e "${GREEN}[5/6]${NC}  Buildx builder..."
BUILDER_NAME="vikingbot-builder"

if ! docker buildx inspect "${BUILDER_NAME}" &> /dev/null; then
    echo "   builder ..."
    docker buildx create --name "${BUILDER_NAME}" --use
else
    echo "   builder ..."
    docker buildx use "${BUILDER_NAME}"
fi
echo -e "  ${GREEN}${NC} Builder "

echo -e "${GREEN}[6/6]${NC} ..."
echo ""

cd "$PROJECT_ROOT"

BUILD_ARGS=""
if [ "$NO_CACHE" = "true" ]; then
    BUILD_ARGS="--no-cache"
fi

if [ "$PUSH" = "true" ]; then
    echo ": "
    echo ": ${FULL_IMAGE_NAME}"
    echo ""

    docker buildx build $BUILD_ARGS \
        -f "$DOCKERFILE" \
        -t "${FULL_IMAGE_NAME}" \
        --platform "${PLATFORMS}" \
        --push \
        .
else
    echo ": "
    echo ""
    echo -e "${YELLOW}  : buildx load ${NC}"
    echo -e "   ...${NC}"
    echo ""

    if [[ "$(uname -m)" == "arm64" ]] || [[ "$(uname -m)" == "aarch64" ]]; then
        LOCAL_PLATFORM="linux/arm64"
    else
        LOCAL_PLATFORM="linux/amd64"
    fi

    echo ": ${LOCAL_PLATFORM}"
    echo ""

    docker buildx build $BUILD_ARGS \
        -f "$DOCKERFILE" \
        -t "${FULL_IMAGE_NAME}" \
        --platform "${LOCAL_PLATFORM}" \
        --load \
        .
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  !${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo ":"
echo "  : ${FULL_IMAGE_NAME}"
echo "  : ${PLATFORMS}"
echo ""
echo ":"
echo "  :            ${YELLOW}docker images ${IMAGE_NAME}${NC}"
if [ "$PUSH" != "true" ]; then
    echo "  :        ${YELLOW}docker run --rm ${FULL_IMAGE_NAME} status${NC}"
fi
echo ""
echo ""
echo "  Windows/Mac/Linux (Intel):   linux/amd64 "
echo "  Mac (Apple Silicon):         linux/arm64 "
echo "  Linux ARM :             linux/arm64 "
echo ""
echo ""
echo "  REGISTRY=my-registry.com PUSH=true ./deploy/docker/build-multiarch.sh"
echo ""
