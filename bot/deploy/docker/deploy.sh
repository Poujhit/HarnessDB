#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"

RED=$'\033[0;31m'
GREEN=$'\033[0;32m'
YELLOW=$'\033[1;33m'
BLUE=$'\033[0;34m'
NC=$'\033[0m'

CONTAINER_NAME=${CONTAINER_NAME:-vikingbot}
IMAGE_NAME=${IMAGE_NAME:-vikingbot}
IMAGE_TAG=${IMAGE_TAG:-latest}
HOST_PORT=${HOST_PORT:-18791}
COMMAND=${COMMAND:-gateway}
AUTO_BUILD=${AUTO_BUILD:-true}
PLATFORM=${PLATFORM:-linux/amd64}
VIKINGBOT_DIR="$HOME/.vikingbot"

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
echo -e "  ${GREEN}${NC} Docker : ${PLATFORM}"

echo -e "${GREEN}[2/6]${NC}  ${IMAGE_NAME}:${IMAGE_TAG}..."
if ! docker images --format "{{.Repository}}:{{.Tag}}" | grep -q "^${IMAGE_NAME}:${IMAGE_TAG}$"; then
    if [ "$AUTO_BUILD" = "true" ]; then
        echo -e "  ${YELLOW}...${NC}"
        PLATFORM="$PLATFORM" IMAGE_NAME="$IMAGE_NAME" IMAGE_TAG="$IMAGE_TAG" \
            "$SCRIPT_DIR/build-image.sh"
    else
        echo -e "${RED}:  build-image.sh${NC}"
        exit 1
    fi
else
    echo -e "  ${GREEN}${NC} "
fi

echo -e "${GREEN}[3/6]${NC}  ${VIKINGBOT_DIR}..."
mkdir -p "$VIKINGBOT_DIR/workspace" "$VIKINGBOT_DIR/sessions" "$VIKINGBOT_DIR/sandboxes" "$VIKINGBOT_DIR/bridge"
touch "$VIKINGBOT_DIR/ov.conf"
echo -e "  ${GREEN}${NC} "

echo -e "${GREEN}[4/6]${NC} ..."
CONFIG_FILE="$VIKINGBOT_DIR/config.json"
if [ ! -f "$CONFIG_FILE" ]; then
    echo -e "  ${YELLOW}...${NC}"
    cat > "$CONFIG_FILE" << 'EOF'
{
  "providers": {
    "openrouter": {
      "apiKey": ""
    }
  },
  "agents": {
    "defaults": {
      "model": "openrouter/anthropic/claude-3.5-sonnet"
    }
  },
  "gateway": {
    "host": "0.0.0.0",
    "port": 18791
  }
}
EOF
    echo ""
    echo -e "${YELLOW}     API Keys:${NC}"
    echo -e "     ${YELLOW}$CONFIG_FILE${NC}"
    echo ""
    exit 1
else
    echo -e "  ${GREEN}${NC} "
fi

echo -e "${GREEN}[5/6]${NC} ..."
if docker ps -aq -f "name=^/${CONTAINER_NAME}$" | grep -q .; then
    docker rm -f "${CONTAINER_NAME}" > /dev/null
    echo -e "  ${GREEN}${NC} "
else
    echo -e "  ${GREEN}${NC} "
fi

echo -e "${GREEN}[6/6]${NC} ..."
echo "  : ${CONTAINER_NAME}"
echo "  :   ${IMAGE_NAME}:${IMAGE_TAG}"
echo "  :   vikingbot ${COMMAND}"
echo "  :   ${HOST_PORT}  18791"
echo "  :   ${VIKINGBOT_DIR}  /root/.vikingbot"
echo ""

docker run -d \
    --name "${CONTAINER_NAME}" \
    --restart unless-stopped \
    --platform "${PLATFORM}" \
    -v "${VIKINGBOT_DIR}:/root/.vikingbot" \
    -p "${HOST_PORT}:18791" \
    -e OPENVIKING_CONFIG_FILE=/root/.vikingbot/ov.conf \
    "${IMAGE_NAME}:${IMAGE_TAG}" \
    "${COMMAND}"

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  !${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "  : ${YELLOW}http://localhost:${HOST_PORT}${NC}"
echo ""
echo ":"
echo "  :  ${YELLOW}docker logs -f ${CONTAINER_NAME}${NC}"
echo "  :  ${YELLOW}docker exec -it ${CONTAINER_NAME} bash${NC}"
echo "  :      ${YELLOW}docker restart ${CONTAINER_NAME}${NC}"
echo "  :      ${YELLOW}./deploy/docker/stop.sh${NC}"
echo ""
echo " (Ctrl+C )..."
echo "----------------------------------------"
docker logs --tail 20 -f "${CONTAINER_NAME}"
