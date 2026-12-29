#!/usr/bin/env bash
set -euo pipefail
image=$1
variant=$2
prefix=/notebook/ci/scene/
container=$(docker run -d -e NB_PREFIX="$prefix" -e JUPYTER_TOKEN=ci-test "$image")
trap 'docker rm -f "$container" >/dev/null' EXIT
if ! docker exec "$container" curl -fsS --retry 25 --retry-delay 2 --retry-all-errors \
    -H 'Authorization: token ci-test' "http://localhost:8888${prefix}api/kernelspecs" | jq -e '.kernelspecs.python3'; then
    docker logs "$container"
    exit 1
fi
docker exec "$container" bash -ec 'ps -u jovyan -o args | grep -q "jupyter"; ssh-keyscan -T 5 -t ed25519 localhost'
docker exec -u jovyan "$container" bash -ec 'test -w "$HOME"; test -w /workspace; sudo -n true; blender --version'
docker exec -u jovyan "$container" python -c 'from pxr import Usd; import trimesh, ipykernel; print(Usd.GetVersion())'
if [[ $variant == tools-dev ]]; then
    docker exec -u jovyan "$container" scene --help
else
    docker exec -u jovyan "$container" bash -ec '! command -v scene'
fi
