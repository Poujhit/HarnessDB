#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

RED=$'\033[0;31m'
GREEN=$'\033[0;32m'
YELLOW=$'\033[1;33m'
BLUE=$'\033[0;34m'
NC=$'\033[0m'

IMAGE_NAME=${IMAGE_NAME:-vikingbot}
IMAGE_TAG=${IMAGE_TAG:-latest}
DOCKERFILE=${DOCKERFILE:-deploy/docker/Dockerfile}
NO_CACHE=${NO_CACHE:-false}
PUSH=${PUSH:-false}
REGISTRY=${REGISTRY:-}
PLATFORM=${PLATFORM:-linux/amd64}

if [ -n "$REGISTRY" ]; then
    FULL_IMAGE="${REGISTRY}/${IMAGE_NAME}:${IMAGE_TAG}"
else
    FULL_IMAGE="${IMAGE_NAME}:${IMAGE_TAG}"
fi

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Vikingbot ${NC}"
echo -e "${BLUE}========================================${NC}"
echo "  : ${FULL_IMAGE}"
echo "  : ${PLATFORM}"
echo "  Dockerfile: ${DOCKERFILE}"
echo ""

if ! command -v docker &> /dev/null; then
    echo -e "${RED}: Docker ${NC}"
    exit 1
fi

if [ ! -f "$PROJECT_ROOT/$DOCKERFILE" ]; then
    echo -e "${RED}: Dockerfile : $PROJECT_ROOT/$DOCKERFILE${NC}"
    exit 1
fi

cd "$PROJECT_ROOT"

BUILD_ARGS="--platform ${PLATFORM}"
[ "$NO_CACHE" = "true" ] && BUILD_ARGS="$BUILD_ARGS --no-cache"
[ "$PUSH" = "true"     ] && BUILD_ARGS="$BUILD_ARGS --push" || BUILD_ARGS="$BUILD_ARGS --load"

echo -e "${GREEN}...${NC}"
docker buildx build $BUILD_ARGS \
    -f "$DOCKERFILE" \
    -t "${FULL_IMAGE}" \
    .

echo ""
echo -e "${GREEN}: ${FULL_IMAGE}${NC}"
echo ""
echo ":"
echo "  : ${YELLOW}docker run --rm ${FULL_IMAGE} status${NC}"
echo "  : ${YELLOW}./deploy/docker/deploy.sh${NC}"
echo "  :"
echo "    ${YELLOW}PUSH=true REGISTRY=my-registry.com ./deploy/docker/build-image.sh${NC}"
