#!/bin/bash
# Flatpak launcher for GoldenNugget.
# Runs the unpackaged Python source bundled under /app/share.
exec /usr/bin/python3 /app/share/org.goldenshq.GoldenNugget/main_app.py "$@"
