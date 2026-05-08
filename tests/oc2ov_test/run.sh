#!/bin/bash

set -e

if [[ "$VIRTUAL_ENV" == "" ]]; then
    echo "..."
    source venv/bin/activate
fi

echo "====================================="
echo " OpenClaw "
echo "====================================="
echo ""

if [ "$1" = "--help" ] || [ "$1" = "-h" ]; then
    echo ": $0 []"
    echo ""
    echo ":"
    echo "  -h,
    echo "  -a,
    echo "  -p,
    echo "  -c,
    echo "  -x,
    echo "  -v,
    echo "  -r,
    echo ""
    exit 0
fi

VERBOSE=""
REPORT=""
TEST_TYPE=""

while [[ $# -gt 0 ]]; do
    case $1 in
        -v|--verbose)
            VERBOSE="-v"
            shift
            ;;
        -r|--report)
            REPORT="--html=reports/test_report.html --self-contained-html"
            shift
            ;;
        -a|--all)
            TEST_TYPE=""
            shift
            ;;
        -p|--p0)
            TEST_TYPE="tests/p0/"
            shift
            ;;
        -c|--crud)
            TEST_TYPE="tests/crud/"
            shift
            ;;
        -x|--complex)
            TEST_TYPE="tests/complex/"
            shift
            ;;
        *)
            echo ": $1"
            echo " -h "
            exit 1
            ;;
    esac
done

mkdir -p reports logs

if [ -n "$TEST_TYPE" ]; then
    echo " $TEST_TYPE ..."
    pytest $TEST_TYPE $VERBOSE $REPORT
else
    echo " pytest ..."
    pytest test_pytest.py $VERBOSE $REPORT
fi

echo ""
echo "====================================="
echo ""
echo "====================================="
if [ -n "$REPORT" ]; then
    echo ": reports/test_report.html"
    echo " 'open reports/test_report.html' "
fi
echo ""
