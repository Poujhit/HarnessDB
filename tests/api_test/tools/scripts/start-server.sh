#!/bin/bash
set -e

envsubst < /etc/openviking/ov.conf.template > /etc/openviking/ov.conf

echo "Generated configuration:"
cat /etc/openviking/ov.conf

exec openviking server start
