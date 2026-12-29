# syntax=docker/dockerfile:1
FROM nvidia/cuda:12.4.1-runtime-ubuntu22.04

ENV NVIDIA_DRIVER_CAPABILITIES=compute,utility,graphics,video \
    LANG=C.UTF-8 PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    UV_PYTHON_INSTALL_DIR=/opt/python UV_NO_CACHE=1 \
    VIRTUAL_ENV=/opt/envs/scene \
    PATH=/opt/envs/scene/bin:/opt/blender:/usr/local/bin:${PATH}

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    ca-certificates curl git git-lfs jq ripgrep tmux vim less openssh-client unzip xz-utils \
    ffmpeg colmap xvfb xauth libegl1 libgl1 libglu1-mesa libvulkan1 libglx0 libopengl0 \
    libx11-6 libxext6 libxrender1 libxi6 libxxf86vm1 libxfixes3 libxrandr2 libxinerama1 \
    libxcursor1 libxkbcommon0 libxkbcommon-x11-0 libsm6 libice6 libfontconfig1 libfreetype6 \
    libdbus-1-3 libasound2 libgomp1 libglib2.0-0 libxss1 libnss3 libxcb-cursor0 \
    && rm -rf /var/lib/apt/lists/*

ARG BLENDER_VERSION=4.5.18
ARG BLENDER_SHA256=1109ac2261edee8d1074283ddefc6f150a7590e1d6c73ac00144ce64cc81ffad
RUN curl -fsSL --retry 5 "https://download.blender.org/release/Blender4.5/blender-${BLENDER_VERSION}-linux-x64.tar.xz" -o /tmp/blender.tar.xz \
    && echo "${BLENDER_SHA256}  /tmp/blender.tar.xz" | sha256sum -c - \
    && mkdir /opt/blender && tar -xJf /tmp/blender.tar.xz -C /opt/blender --strip-components=1 \
    && rm /tmp/blender.tar.xz

ARG NODE_VERSION=24.24.0
ARG NODE_SHA256=e18f625c59096773a08eabc889e41a9b44a265478ca3ad36441b66f8216dde17
RUN curl -fsSL --retry 5 "https://nodejs.org/dist/v${NODE_VERSION}/node-v${NODE_VERSION}-linux-x64.tar.xz" -o /tmp/node.tar.xz \
    && echo "${NODE_SHA256}  /tmp/node.tar.xz" | sha256sum -c - \
    && tar -xJf /tmp/node.tar.xz -C /usr/local --strip-components=1 \
    && rm /tmp/node.tar.xz \
    && npm install --global --no-audit --no-fund @openai/codex@0.180.0 @google/gemini-cli@0.74.1 \
    && npm cache clean --force && codex --version && gemini --version

COPY --from=ghcr.io/astral-sh/uv:0.9.18 /uv /uvx /usr/local/bin/
COPY docker/apps/scene-reconstruction-agent-v1/requirements.txt /opt/scene-requirements.txt
RUN uv venv --seed --python 3.11.14 "$VIRTUAL_ENV" \
    && uv pip install --python "$VIRTUAL_ENV/bin/python" -r /opt/scene-requirements.txt \
    && uv pip check --python "$VIRTUAL_ENV/bin/python" \
    && uv pip install --python /opt/blender/4.5/python/bin/python3.11 \
        numpy==1.26.4 scipy==1.15.3 trimesh==4.9.0 pillow==11.3.0 requests \
    && python -c 'import av, cv2, open3d, pymeshlab, xatlas, trimesh, scipy, skimage; from pxr import Usd; print(Usd.GetVersion())' \
    && blender -b --factory-startup --python-exit-code 1 --python-expr \
        'import bpy, scipy, numpy, trimesh, PIL, requests; assert bpy.app.build_options.usd and bpy.app.build_options.cycles' \
    && colmap -h >/dev/null && ffprobe -version >/dev/null

RUN mkdir -p /workspace /assets_lib /models && chmod 1777 /workspace
WORKDIR /workspace
CMD ["/bin/bash"]
