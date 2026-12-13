#!/bin/sh
set -eu
cd "$(dirname "$0")"
for py in python3.12 python3 python; do
    if "$py" -I -c 'import sys; sys.exit(sys.version_info < (3,12))' 2>/dev/null; then
        exec "$py" -I bootstrap.py "$@"
    fi
done
echo 'Nova braucht Python 3.12 mit venv. Bitte Python 3.12 installieren.' >&2
exit 1
