#!/usr/bin/env bash
# Copy this case's fixtures into the run's workspace.
set -euo pipefail
cp -R "$(dirname "$0")/fixtures/." .
