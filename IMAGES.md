# Docker Images

| 项目 | Docker 镜像 | CUDA | PyTorch | 论文 | 描述 |
|------|------------|------|---------|------|------|
| C4G | `ghcr.io/wangxinjian1108/c4g` | 12.1 | 2.2.0 | [Project Page](https://cvlab-kaist.github.io/C4G) | 紧凑高斯学习全局运动，前馈式 4D 重建 (KAIST + ETH + Sony AI) |
| bge-m3 | `ghcr.io/wangxinjian1108/bge-m3` | CPU-only | 2.6.0 | [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) | 小型 BGE-M3 embedding 推理镜像，内置 PyTorch 权重和 HTTP/CLI 入口，支持 dense / sparse / ColBERT |
| bge-m3-gpu | `ghcr.io/wangxinjian1108/bge-m3-gpu` | 12.4 | 2.6.0 cu124 | [BAAI/bge-m3](https://huggingface.co/BAAI/bge-m3) | BGE-M3 GPU embedding 推理镜像，内置权重，默认 CUDA/FP16，支持 dense / sparse / ColBERT |
| colmap | `ghcr.io/wangxinjian1108/colmap` | 12.6 | latest | [CVPR 2016](https://demuc.de/papers/schoenberger2016sfm.pdf) | Structure-from-Motion 和 Multi-View Stereo 管道 |
| dvlt | `ghcr.io/wangxinjian1108/dvlt` | 12.4 | 2.5.1 | [arXiv:2605.30215](https://arxiv.org/abs/2605.30215) | Déjà View：循环 Transformer 用于多视角 3D 重建 (NVIDIA) |
| Fast-FoundationStereo | `ghcr.io/wangxinjian1108/fast-foundationstereo` | 12.4 | 2.6.0 | [arXiv:2512.11130](https://arxiv.org/abs/2512.11130) | Fast-FoundationStereo：实时零样本立体匹配，CVPR 2026 (NVIDIA) |
| FoundationStereo | `ghcr.io/wangxinjian1108/foundationstereo` | 12.4 | 2.4.1 | [arXiv:2501.09898](https://arxiv.org/abs/2501.09898) | 立体匹配基础模型，CVPR 2025 Oral (Best Paper Nomination) |
| hierarchical-3d-gaussians | `ghcr.io/wangxinjian1108/hierarchical-3d-gaussians` | 11.8 | 2.0.1 | [SIGGRAPH 2024](https://repo-sam.inria.fr/fungraph/hierarchical-3d-gaussians/) | 层次化 3D 高斯表示，超大规模场景实时渲染 |
| human-motion-gen-v1 | `ghcr.io/wangxinjian1108/human-motion-gen-v1` | 12.8 | 2.5.1 / 2.1.0 | 聚合 HY-Motion-1.0 / ARDY / Kimodo / DART | 人体动作生成：四个模型各自独立 conda env，含 torch 2.1~2.5，不含模型权重 |
| human-object-interaction-v1 | `ghcr.io/wangxinjian1108/human-object-interaction-v1` | SDK 12.8 / runtime 11.3、12.4 | 1.11.0 / 2.5.1 | 聚合 CHOIS / OMOMO / Kimodo | 人体与物体交互及动作生成：CHOIS、OMOMO 共用 hoi env，Kimodo 独立 env，含 Blender 3.6.3；`:latest` 无权重，另提供 [`:with-weights`](docker/apps/human-object-interaction-v1-weights/README.md) 离线权重版 |
| lingbot-map | `ghcr.io/wangxinjian1108/lingbot-map` | 12.8 | 2.8.0 | [arXiv:2604.14141](https://arxiv.org/abs/2604.14141) | 语言引导的建图方法 |
| LoGeR | `ghcr.io/wangxinjian1108/loger` | 12.6 | 2.6.0 | [arXiv:2603.03269](https://arxiv.org/abs/2603.03269) | 长上下文几何重建，混合记忆机制 |
| map-anything | `ghcr.io/wangxinjian1108/map-anything` | 12.6 | latest | [arXiv:2509.13414](https://arxiv.org/abs/2509.13414) | 通用语义建图 (Meta Research) |
| Open-d4rt | `ghcr.io/wangxinjian1108/open-d4rt` | 12.4 | 2.6.0 | [Project Page](https://d4rt-paper.github.io/) | D4RT 非官方实现：4D 重建与跟踪 (RHOS Team / SJTU MVIG) |
| Pi-Long | `ghcr.io/wangxinjian1108/pi-long` | 11.8 | 2.5.1 | 无独立论文，参考 [VGGT-Long](https://arxiv.org/abs/2507.16443) + [Pi3](https://arxiv.org/abs/2507.13347) | 基于 VGGT-Long 和 Pi3 的长序列重建 |
| Pi3 | `ghcr.io/wangxinjian1108/pi3` | 12.4 | 2.5.1 | [arXiv:2507.13347](https://arxiv.org/abs/2507.13347) | 可扩展的置换等变视觉几何学习 |
| Pi4 | `ghcr.io/wangxinjian1108/pi4` | 12.6 | 2.12.1 cu126 | [arXiv:2611.23144](https://arxiv.org/abs/2611.23144) | 单图、多视图和视频的 4D 场景几何及运动推理；权重需另行下载 |
| Qwen3-VL | `ghcr.io/wangxinjian1108/qwen3-vl` | 12.8 | latest | [arXiv:2511.21631](https://arxiv.org/abs/2511.21631) | Qwen3 视觉语言模型：多模态推理、OCR、视频理解 (Alibaba Qwen) |
| sam3 | `ghcr.io/wangxinjian1108/sam3` | 12.8 | 2.10.0 | [arXiv:2511.16719](https://arxiv.org/abs/2511.16719) | Segment Anything with Concepts (Meta AI) |
| sam3-train | `ghcr.io/wangxinjian1108/sam3-train` | 12.8 | 2.10.0 | [arXiv:2511.16719](https://arxiv.org/abs/2511.16719) | sam3 训练镜像：基于 sam3:latest + `[train]` extras (hydra-core / submitit / tensorboard / fvcore / fairscale / torchmetrics 等) |
| Scal3R | `ghcr.io/wangxinjian1108/scal3r` | 12.8 | latest | [arXiv:2604.08542](https://arxiv.org/abs/2604.08542) | 可扩展 3D 重建，CVPR 2026 Highlight |
| scene-edit-models-v1 | `ghcr.io/wangxinjian1108/scene-edit-models-v1` | 12.8 | 2.7.0 / 2.8.0 | 聚合 SkinTokens / Qwen3-VL，参考各成员论文 | 场景编辑镜像：SkinTokens + Qwen3-VL（独立 conda env）+ Blender 4.5.3，不含模型权重 |
| scene-edit-models-v2 | `ghcr.io/wangxinjian1108/scene-edit-models-v2` | 12.8 | 2.7.0 / 2.8.0 / GVHMR | 聚合 SkinTokens / Qwen3-VL / GVHMR / Motion2MixamoRig | 场景编辑 v2：在 v1 基础上增加 GVHMR 推理环境（`gvhmr`）与 Motion2MixamoRig（`m2mr`），不含模型权重 |
| scene-edit-models-v3 | `ghcr.io/wangxinjian1108/scene-edit-models-v3` | 12.8 | 2.5.1 / 2.7.0 / 2.8.0 / GVHMR | 聚合 SkinTokens / Qwen3-VL / GVHMR / Motion2MixamoRig / Kimodo | 场景编辑 v3：在 v2 基础上增加 Kimodo（`kimodo` 环境，transformers 5.1.0），不含模型权重 |
| scene-edit-models-v4 | `ghcr.io/wangxinjian1108/scene-edit-models-v4` | 12.8 | 2.5.1 / 2.6.0 / 2.7.0 / 2.8.0 / GVHMR | 聚合 SkinTokens / Kimodo / GVHMR / TRELLIS.2（含 v3 全部组件） | 场景编辑 v4：在 v3 基础上增加 TRELLIS.2（`trellis2` 环境：image-to-3D，含 flash-attn / nvdiffrast / o-voxel 等扩展），不含模型权重 |
| scene-reconstruction-agent-v1 | `ghcr.io/wangxinjian1108/scene-reconstruction-agent-v1` | 12.4 | — | [使用文档](docs/usage/scene-reconstruction-agent-v1.md) | Blender 4.5 LTS、OpenUSD、FFmpeg、COLMAP、Codex / Gemini CLI；基础版 `latest`、Notebook `dev`、工具版 `tools`、工具 Notebook `tools-dev`；无模型推理及权重 |
| SkinTokens | `ghcr.io/wangxinjian1108/skintokens` | 12.8 | 2.7.0 | [arXiv:2602.04805](https://arxiv.org/abs/2602.04805) | SkinTokens/TokenRig：统一自回归绑定，单张网格直接生成骨架层级 + 逐顶点蒙皮权重 (VAST-AI / Tripo) |
| StreamVGGT | `ghcr.io/wangxinjian1108/streamvggt` | 12.1 | 2.3.1 | [arXiv:2507.11539](https://arxiv.org/abs/2507.11539) | 实时流式 4D 视觉几何感知 |
| SurroundNEXO | `ghcr.io/wangxinjian1108/surroundnexo` | 12.6 | latest | [arXiv:2606.16960](https://arxiv.org/abs/2606.16960) | 自动驾驶环视低重叠场景的自我中心度量深度，前馈式跨视角一致几何 (SJTU AI + Hello Inc.) |
| vggt | `ghcr.io/wangxinjian1108/vggt` | 12.1 | 2.3.1 | [arXiv:2503.11651](https://arxiv.org/abs/2503.11651) | Visual Geometry Grounded Transformer (Oxford VGG + Meta AI) |
| VGGT-Long | `ghcr.io/wangxinjian1108/vggt-long` | 11.8 | 2.5.1 | [arXiv:2507.16443](https://arxiv.org/abs/2507.16443) | 将 VGGT 扩展到公里级长 RGB 序列 |
| vggt-omega | `ghcr.io/wangxinjian1108/vggt-omega` | 12.6 | 2.6.0 | [arXiv:2605.15195](https://arxiv.org/abs/2605.15195) | VGGT-Ω：前馈式相机与深度重建 (Oxford VGG + Meta AI), CVPR 2026 |
| vrec-models-train-v1 | `ghcr.io/wangxinjian1108/vrec-models-train-v1` | 12.8 | mixed | 聚合多模型，参考各成员论文 | 训练镜像：基于 vrec-models-v1:latest，sam3 env 加 `[train]` extras（其余 env 不变） |
| vrec-models-v1 | `ghcr.io/wangxinjian1108/vrec-models-v1` | 12.8 | mixed | 聚合多模型，参考各成员论文 | 聚合推理镜像：Fast-FoundationStereo + Pi3 + vggt-omega + sam3，4 个独立 conda env 共存于一镜像 |
| ZipMap | `ghcr.io/wangxinjian1108/zipmap` | 12.6 | 2.6.0 | [arXiv:2603.04385](https://arxiv.org/abs/2603.04385) | 线性时间有状态 3D 重建 (Google Research) |

共 35 个镜像，23 篇独立论文（聚合镜像中的 CHOIS、OMOMO 等论文另见各模型仓库）。
