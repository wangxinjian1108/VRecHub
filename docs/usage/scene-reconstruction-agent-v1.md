# Scene Reconstruction Agent v1：Blender 工作区与 UE 交付

同一个镜像名：`ghcr.io/wangxinjian1108/scene-reconstruction-agent-v1`。四个标签只改变两件事：是否提供 `scene` 工具、是否启动集群 Notebook。

| 标签 | 适用场景 | 自带 `scene` 和指南 | JupyterLab + SSH |
| --- | --- | --- | --- |
| `latest` | 命令行，Agent 自行编写脚本 | 否 | 否 |
| `dev` | 集群 Notebook，Agent 自行编写脚本 | 否 | 是 |
| `tools` | 命令行，可选用抽帧、检查、预览和导出工具 | 是 | 否 |
| `tools-dev` | 集群 Notebook，带同一套可选工具 | 是 | 是 |

想观察 Agent 自己会怎么做，在集群选 `dev`。想比较预置工具的影响，用同一输入、提示词、GPU 和独立的空工作目录再跑 `tools-dev`。基础版没有预置任务脚本、工作区 `AGENTS.md` 或强制执行的流程。

共同环境：CUDA 12.4 运行时、EGL/OpenGL/Vulkan、Xvfb、FFmpeg/ffprobe、发行版 COLMAP、Blender 4.5 LTS、Node.js、Codex CLI 和 Gemini CLI。没有 PyTorch、重建/分割模型、模型权重、UE 引擎或登录凭据。Agent 在运行时按各自的登录方式配置；使用集群时由平台注入凭据。该镜像提供工作环境，不会自动把视频重建为场景。

## 命令行启动

```bash
IMAGE=ghcr.io/wangxinjian1108/scene-reconstruction-agent-v1
mkdir -p workspace assets_lib
docker run --rm -it --gpus all --shm-size=4g \
  -v "$PWD/workspace:/workspace" -v "$PWD/assets_lib:/assets_lib:ro" \
  "$IMAGE:latest" bash
```

需要工具时将标签改为 `tools`。不需要 GPU 时可以去掉 `--gpus all`，工具预览需显式指定 `--device CPU`。GPU 节点需要 NVIDIA 容器运行时，镜像声明 `NVIDIA_DRIVER_CAPABILITIES=compute,utility,graphics,video`。老式窗口程序可用 `xvfb-run -a`。COLMAP 按 CPU 路径使用，不依赖 GPU 版稠密重建。

容器内可直接进入 `codex` 或 `gemini`。两套 Python 按用途调用：

```bash
python -c 'import av, cv2, trimesh, open3d, pymeshlab, xatlas; from pxr import Usd; print(Usd.GetVersion())'
blender -b --factory-startup --python-exit-code 1 --python-expr 'import bpy, numpy, scipy, trimesh, PIL, requests; print(bpy.app.version_string)'
blender -b --factory-startup --python-exit-code 1 --python /workspace/build_scene.py
```

`python` 指向 `/opt/envs/scene/bin/python`。操作 `bpy` 的脚本由 Blender 内置 Python 执行。最后一行的 `build_scene.py` 由你或 Agent 提供。`pxr` 是 OpenUSD 的 Python API，不要求额外的 `usdchecker` 可执行文件。

## 集群 Notebook（`dev` / `tools-dev`）

在 Notebook 平台选择自定义镜像，保留默认命令 `/init`。s6 以 root 启动 sshd，再以 `jovyan`（UID 1000、GID 100，可免密 sudo）运行 JupyterLab。单用户实例使用独立 PVC。若调度策略强制 `runAsNonRoot`，请使用下文的 Jupyter 单服务配置。

| 配置 | 值 |
| --- | --- |
| 服务端口 | Jupyter `8888`，按需暴露 SSH `22`，可用 `JUPYTER_PORT`、`SSH_PORT` 改写 |
| `NB_PREFIX` | 对应平台转发的路径，例如 `/notebook/my-namespace/scene/`，默认 `/` |
| `JUPYTER_ROOT` | 默认 `/home/jovyan`；想直接浏览共享项目卷可设为 `/workspace` |
| 持久化 | `/home/jovyan` 保存用户设置，`/workspace` 存项目，两者均需 UID 1000 可写；素材卷 `/assets_lib` 只读 |
| 认证 | 默认随机令牌。可通过 Secret 设置 `JUPYTER_TOKEN`；仅在受认证网关保护、无法直连时用 `NB_TRUST_PROXY=1` 且不传令牌 |
| GPU | 请求 `nvidia.com/gpu: 1`，保留图形驱动能力，建议给 `/dev/shm` 挂内存卷 |
| SSH | 使用 `jovyan` 公钥登录，公钥放 `/home/jovyan/.ssh/authorized_keys`，目录 `0700`，文件 `0600`，属主 `1000:100`。主机密钥在首次启动时生成 |

用 Docker 模拟带前缀的部署，访问 `http://127.0.0.1:8888/notebook/demo/scene/lab`，输入启动日志的令牌：

```bash
docker run --rm --gpus all --shm-size=4g \
  -p 127.0.0.1:8888:8888 -p 127.0.0.1:2222:22 \
  -e NB_PREFIX=/notebook/demo/scene/ \
  -v scene-home:/home/jovyan -v scene-projects:/workspace \
  ghcr.io/wangxinjian1108/scene-reconstruction-agent-v1:dev
```

只允许运行普通用户的集群，可以覆盖 Notebook 的容器配置（此模式不启动 SSH，使用默认令牌或 Secret 中的令牌）：

```yaml
securityContext:
  runAsUser: 1000
  runAsGroup: 100
  runAsNonRoot: true
command: ["/bin/bash", "-ec"]
args:
  - |
    exec jupyter lab --no-browser --ip=0.0.0.0 --port="${JUPYTER_PORT:-8888}" \
      --ServerApp.base_url="${NB_PREFIX:-/}" --ServerApp.root_dir="${JUPYTER_ROOT:-$HOME}"
```

## 可选工具（`tools` / `tools-dev`）

工具说明位于 `/opt/scene-agent/ENV_GUIDE.md`，用 `scene --help` 查看入口。下面假设已准备好 `clip.mp4`，且 Agent 或用户已创建 `scene.blend`。

```bash
cd /workspace
scene frames clip.mp4 refs --indices 0 30 60
scene inspect scene.blend state.json --frame 1
scene check scene.blend audit.json
scene preview scene.blend front.png --camera Camera --frame 1 --width 960 --samples 4
scene preview scene.blend top.png --view top
scene preview scene.blend iso.png --view iso
scene compare refs/000000.png front.png pair.png
scene compare refs/000000.png front.png overlay.png --overlay 0.5
scene export scene.blend exports/take01 --animation
```

- 视频从第 0 帧开始按解码顺序抽取，记录时间到 `refs/seconds.json`。Blender 用工程的实际帧号，按时间对齐后再比较。叠图要求宽高比相同。检查图由 Agent 或用户查看，脚本本身不调用大模型。
- `inspect` 输出父子关系、世界矩阵、包围盒、材质和相机参数。`preview` 默认使用 Cycles OptiX，没有对应设备会失败；可指定 `--device CUDA` 或 `--device CPU`。俯视与斜视临时构造正交相机，不改源工程。
- `check` 与 `export` 都检查当前帧的可渲染网格、变换、UV、非流形边和图片路径。缺失普通贴图、空网格或退化变换会阻止导出。外部图片、未应用旋转或缩放等默认告警，`--strict` 将告警视为错误。脚本不会自动烘焙节点、修改骨骼或应用变换。

### 交给 UE

`frames` 和 `export` 必须指定新的目录。UE 端只消费非隐藏、含 `READY` 的导出目录。一次导出包含 `scene.usdc`、引用的 `textures/`、`audit.json`、`manifest.json` 和 `READY`。请整体传递目录，并另存源 `.blend` 工程。静态场景省略 `--animation`。需要备选格式时：

```bash
scene export scene.blend exports/prop-glb --format glb
scene export scene.blend exports/prop-fbx --format fbx
```

USDC 用 `pxr` 重开并检查米制、Z 向上、网格存在以及文件依赖是否完整且位于导出包内。GLB 和 FBX 在 Blender 检查后只验证文件生成且非空。UE 侧使用独立引擎导入，先用 1 米参照物确认尺寸是 100 厘米，再检查左右方向、相机、法线和材质；程序化节点必要时烘焙。避免在 Blender 和 UE 两端重复乘 100。

## 构建与复现

[GitHub Actions](../../.github/workflows/docker-scene-reconstruction-agent-v1.yml) 在 Linux x86-64 runner 上先构建公共层，随后派生其余三个标签。PR 只测试，`master` 发布四个固定标签及对应提交标签 `sha-<7位>`、`dev-sha-<7位>`、`tools-sha-<7位>`、`tools-dev-sha-<7位>`。集群长期复用时建议固定提交标签或镜像 digest。
