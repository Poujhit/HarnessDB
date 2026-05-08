#!/bin/bash

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  OpenViking API  - ${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""

echo -e "${YELLOW}[1/7]  Python ...${NC}"
PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "Python : $PYTHON_VERSION"
python3 -c "import sys; assert sys.version_info >= (3, 10), 'Python 3.10+ required'"
echo -e "${GREEN} Python ${NC}"
echo ""

echo -e "${YELLOW}[2/7]  OpenViking...${NC}"
cd "$(dirname "$0")/../.."
pip install -e .
echo -e "${GREEN} OpenViking ${NC}"
echo ""

echo -e "${YELLOW}[3/7] ...${NC}"
cd tests/api_test
pip install -r requirements.txt
echo -e "${GREEN} ${NC}"
echo ""

echo -e "${YELLOW}[4/8]  OpenViking ...${NC}"
mkdir -p ~/.openviking
cat > ~/.openviking/ov.conf << EOF
{
  "server": {
    "root_api_key": "test-root-api-key"
  },
  "vlm": {
    "provider": "volcengine",
    "api_key": "dummy-vlm-api-key",
    "model": "doubao-seed-2-0-mini-260215",
    "api_base": "https://ark.cn-beijing.volces.com/api/v3",
    "temperature": 0.1,
    "max_retries": 3
  },
  "embedding": {
    "dense": {
      "provider": "volcengine",
      "api_key": "dummy-embedding-api-key",
      "model": "doubao-embedding-vision-251215",
      "api_base": "https://ark.cn-beijing.volces.com/api/v3",
      "dimension": 1024,
      "input": "multimodal"
    }
  }
}
EOF
echo -e "${GREEN} ${NC}"
echo ""

echo -e "${YELLOW}[5/8] ...${NC}"
find_available_port() {
    local port=1933
    while true; do
        if ! lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
            echo $port
            return
        fi
        port=$((port + 1))
    done
}
SERVER_PORT=$(find_available_port)
echo ": $SERVER_PORT"
echo -e "${GREEN} ${NC}"
echo ""

echo -e "${YELLOW}[6/8]  OpenViking Server...${NC}"
export ROOT_API_KEY=test-root-api-key
export SERVER_PORT=$SERVER_PORT
nohup python -m openviking.server.bootstrap > openviking-server.log 2>&1 &
SERVER_PID=$!
echo $SERVER_PID > openviking-server.pid
echo "Server PID: $SERVER_PID"

echo "..."
for i in {1..30}; do
    if curl -s http://127.0.0.1:$SERVER_PORT/health | grep -q '"healthy":true'; then
        echo -e "${GREEN} ${NC}"
        break
    fi
    echo "... ($i/30)"
    sleep 2
done

if ! curl -s http://127.0.0.1:$SERVER_PORT/health | grep -q '"healthy":true'; then
    echo -e "${RED} ${NC}"
    echo ""
    cat openviking-server.log
    exit 1
fi
echo ""

echo -e "${YELLOW}[7/8]  API ...${NC}"
export OPENVIKING_API_KEY=test-root-api-key
export SERVER_URL=http://127.0.0.1:$SERVER_PORT
python -m pytest . -v --html=api-test-report.html --self-contained-html --ignore=retrieval/ --ignore=resources/test_pack.py --ignore=resources/test_wait_processed.py
TEST_RESULT=$?
echo ""

echo -e "${YELLOW}[8/8]  OpenViking Server...${NC}"
if [ -f openviking-server.pid ]; then
    kill $SERVER_PID 2>/dev/null || true
    pkill -f "openviking.server.bootstrap" 2>/dev/null || true
    rm -f openviking-server.pid
fi
echo -e "${GREEN} ${NC}"
echo ""

echo -e "${GREEN}========================================${NC}"
if [ $TEST_RESULT -eq 0 ]; then
    echo -e "${GREEN}   ${NC}"
else
    echo -e "${RED}   ${NC}"
fi
echo -e "${GREEN}========================================${NC}"
echo ""
echo ": tests/api_test/api-test-report.html"
echo ": tests/api_test/openviking-server.log"
echo ""

exit $TEST_RESULT
