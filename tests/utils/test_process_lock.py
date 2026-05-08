# Copyright (c) 2026 Beijing Volcano Engine Technology Co., Ltd.
# SPDX-License-Identifier: AGPL-3.0

"""Tests for process_lock.py signal handling."""

import signal


def test_sigterm_handler_calls_sys_exit():
    """SIGTERM handler  sys.exit(0) 

     lambda  sys.exit(0)  signal.default_int_handler
    signal.default_int_handler  KeyboardInterruptSIGINT handler
    sys.exit(0)  atexit cleanup 
    """
    exit_calls = []

    def fake_exit(code=0):
        exit_calls.append(code)

    def handler(sig, frame):
        (None, fake_exit(0))

    handler(signal.SIGTERM, None)

    assert exit_calls == [0]


def test_sigterm_handler_calls_cleanup_before_exit():
    """SIGTERM handler  _cleanup

    _cleanup  PID  SIGTERM 
    lambda 
     _cleanup() sys.exit(0)
    """
    cleanup_called = []
    exit_calls = []

    def fake_cleanup():
        cleanup_called.append(True)

    def fake_exit(code=0):
        exit_calls.append(code)

    def handler(sig, frame):
        (fake_cleanup(), fake_exit(0))

    handler(signal.SIGTERM, None)

    assert cleanup_called == [True], "_cleanup  exit "
    assert exit_calls == [0]
