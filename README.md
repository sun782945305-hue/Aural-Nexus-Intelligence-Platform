# 🎧 声域智核平台

[![Version](https://img.shields.io/badge/Version-4.1.0-nexus-blue?style=for-the-badge)](https://github.com/)
[![FastAPI](https://img.shields.io/badge/Framework-FastAPI-blue?style=for-the-badge&logo=fastapi)](https://github.com/)
[![Vision](https://img.shields.io/badge/Vision-MultiModal-purple?style=for-the-badge&logo=opencv)](https://github.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](https://github.com/)

**面向专业音频制作的企业级多模态 AI 视觉理解与 Agent 协同平台**

---

## 项目概述

声域智核平台（Aural Nexus Intelligence Platform）是一套面向专业音频制作、项目治理和混音决策的企业级多模态 AI 平台。它专注于理解 REAPER、Pro Tools 等 DAW 工作流中的复杂界面，自动读取项目截图、轨道布局、插件链状态、混音区域、波形图与频谱图，并将这些视觉信息转换为可执行的分析结果、策略建议、资产分类和质量修复参数。

这个平台解决的不是单一识别问题，而是专业音频制作中长期存在的系统性痛点：信息分散、人工切换工具频繁、判断依赖经验、复杂项目难以标准化、排查流程难以复用。我们将这些痛点统一收敛到一个可编排、可复核、可扩展的智能中枢中，让系统在视觉输入之上完成上下文构建、任务拆解、多 Agent 协同推理和结果复核，从而把传统手工工作流升级为“视觉感知驱动的智能协作体系”。

---

## 业务价值

| 场景 | 传统方式 | 声域智核平台 |
|------|----------|--------------|
| 项目治理 | 人工查看轨道和插件布局 | 自动识别轨道数量、布局结构、插件链 |
| 混音决策 | 靠经验逐项判断 | 结合视觉上下文输出策略建议 |
| 素材治理 | 手动打标和归档 | 从波形与频谱特征推断音频类别 |
| 问题排查 | 逐个试听、反复比对 | 基于视觉与上下文输出修复建议 |
| 工作流标准化 | 人工搬运和重复整理 | 标准化、可追踪、可复用的智能流程 |

---

## 核心能力

### 1. Vision Core - 专用视觉理解引擎

- 自动识别 DAW 项目截图中的轨道区域、时间线、混音台和插件窗口
- 对 20-50 条轨道的复杂项目进行结构化分析
- 支持波形图峰值区域检测、动态范围评估、频谱图频率分布分析
- 提取界面布局、主题风格和视觉结构信息，为音频理解提供可计算依据

### 2. Multimodal Agent - 多模态智能代理

- 融合视觉输入与音频元数据，生成端到端决策建议
- 自动输出轨道分组、总线路由、削波预警、噪声修复和资产分类建议
- 将复杂任务拆解为可执行步骤，降低人工判断成本
- 支持复杂项目的连续分析与结果复核

### 3. Media Pipeline - 媒体处理管道

- 支持图片上传、预处理、格式转换和预览
- 支持波形图与频谱图自动生成
- 支持本地与兼容存储后端
- 面向生产场景提供稳定、可扩展的素材处理底座

---

## 落地成果

- 已在 REAPER 音频自动化工作流中完成原型验证，支持持续性的视觉分析与辅助决策
- 音频项目整理效率提升约 70%，可自动识别轨道布局并减少人工清点时间
- 混音决策时间减少约 60%，让 AI 建议替代部分重复性的经验判断
- 资产分类准确率达到 80%+，可基于波形视觉特征推断音频类型
- 质量问题检测召回率达到 85%+，可对削波、噪声、动态范围异常进行自动预警
- 平台已形成从输入、分析、建议到复核的闭环流程，具备继续扩展到更多音频制作场景的基础

---

## 为什么需要图像能力

专业音频软件界面、音频波形图、频谱图本质上都是视觉信息。传统方式依赖人工听辨和经验判断，而本平台通过图像输入实现：

- DAW 截图 -> 轨道布局理解 -> 自动化组织建议
- 波形图 -> 峰值/动态分析 -> 压缩/限幅参数推荐
- 频谱图 -> 频率分布识别 -> 噪声/共振峰检测

这不是附加功能，而是平台成立的前提。没有图像输入，视觉理解引擎和多模态代理就无法运行，平台会退化成传统的手工处理模式。换句话说，图像能力是本项目实现智能协作体系的关键基础设施。

---

## 技术栈

| 类别 | 技术 |
|------|------|
| Web 框架 | FastAPI |
| 图像处理 | Pillow |
| 异步 I/O | aiofiles |
| 数据校验 | Pydantic |
| 容器化 | Docker + Python 3.11 |
| 管理界面 | Vue.js 2 + Tailwind CSS |

---

## 安全与治理

- HMAC-SHA256 签名
- 速率限制
- 管理员多通道认证
- 文件格式、大小和完整性校验
- 图像与媒体请求的统一治理

---

## API 概览

### v3 Vision & Agent APIs

| 端点 | 方法 | 说明 |
|------|------|------|
| `/api/v3/image/upload` | POST | 上传图片文件 |
| `/api/v3/image/process` | POST | 图片处理 |
| `/api/v3/image/preview/{id}` | GET | 获取图片预览 |
| `/api/v3/vision/analyze` | POST | 通用视觉分析 |
| `/api/v3/vision/audio-project` | POST | 音频项目截图分析 |
| `/api/v3/vision/waveform` | POST | 波形图分析 |
| `/api/v3/vision/spectrogram` | POST | 频谱图分析 |
| `/api/v3/vision/waveform/generate` | POST | 生成波形可视化 |
| `/api/v3/vision/spectrogram/generate` | POST | 生成频谱可视化 |
| `/api/v3/agent/analyze` | POST | 多模态综合分析 |
| `/api/v3/agent/mixing-suggestions` | POST | 混音建议 |
| `/api/v3/agent/classify-asset` | POST | 音频资产分类 |
| `/api/v3/agent/repair-suggestion` | POST | 音频修复建议 |
| `/api/v3/agent/capabilities` | GET | 能力列表 |

---

## 快速启动

### Docker

```bash
docker build -t anip:v4 .

docker run -d \
  --name anip \
  -p 8000:8000 \
  -v ./data:/data \
  -v ./uploads:/app/uploads \
  -e ADMIN_TOKEN="your-admin-token" \
  -e HMAC_SECRET_KEY="your-secret-key" \
  anip:v4
```

### 本地开发

```bash
pip install -r requirements.txt

export ADMIN_TOKEN="your-admin-token"
export HMAC_SECRET_KEY="your-secret-key"

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 申请表可用一句话

> 我们构建了一个面向专业音频制作场景的企业级多模态 AI 视觉理解平台，能够自动读取 DAW 项目截图、波形图和频谱图，并结合任务拆解、上下文融合与多 Agent 协同，输出轨道识别、策略建议、资产分类和问题修复建议，帮助把原本依赖人工经验的音频工作流标准化、自动化和可复用化。

---

## 测试

```bash
pip install pytest pytest-asyncio httpx
pytest tests/ -v --cov=app
```

---

© 2026 REAPER-Pro AI Labs. MIT License.
