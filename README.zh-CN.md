# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <strong>简体中文</strong> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**面向可移植、受治理、可度量、与供应商无关的 AI 基础设施的统一安装器和兼容性层。**

> 本文是英文 [README](README.md) 的翻译摘要，内容以英文版为准。最后同步：2026-12-21。欢迎母语使用者改进译文。

Beta 版 · Apache-2.0 · Python 3.11–3.13 · 最新版本：[![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## 概述

`ai-infrastructure-suite` 是 Linux of AI 生态的轻量元包：一条命令安装七个独立组件，并附带一个小型诊断层，告诉你装了什么、版本是否匹配、还有什么需要处理。它**不包含七个项目的任何业务逻辑**；它只负责安装、描述和诊断，每个组件仍可独立安装和使用。它还提供供应商退出报告（`ai-suite exit-report`）。

本项目是 [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) 生态的一部分，可独立使用。Linux of AI 是独立的开源项目，与 Linux 基金会没有任何隶属、认可或赞助关系。

## 功能

- 一个安装入口，带分层的扩展（`benchmarking`、`local`、`governance`、`observability`、`full`），默认安装保持轻量
- 对照实际已发布版本校准的版本范围
- `ai-suite doctor`：把每个组件归类为 `ok`、`missing`、`incompatible`、`import_error`、`optional`、`not_checked` 或 `unknown`
- 分层的兼容性报告：安装、导入、CLI、离线契约和实时运行时分开报告，绝不合并成一个绿色对勾
- 供应商退出报告：从 12 个维度为离开某个供应商的难度打分（0 = 最易迁移，100 = 锁定最深或没有证据），每一行都标明扫描器亲自重新执行了哪些检查、哪些仍只是证明（attested）
- 该套件只做诊断：从不运行模型；恢复结果针对确定性的离线模拟配置验证，从不是真实的供应商恢复；重新嵌入的质量以**邻域一致性**（neighborhood agreement）衡量，而非搜索质量

## 安装

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## 快速开始

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## 局限与边界

- 七个组件之间的实时运行时集成不由本包测试，也不作此声明（`live_runtime` 始终为 `not_checked`）。
- 已安装不等于能工作；CLI 层只读取元数据，不执行任何东西。
- 导入检查会执行第三方包的导入时代码；不能接受时请使用 `--no-imports`。
- 除 pip 本身外不做完整性校验（无签名检查、无哈希固定）；套件不审计各组件的安全性。
- `ai-suite` 只诊断、不修复。退出报告不是法律意见。

## 安全

尚未发布任何安全公告。

报告漏洞：请在 Security 标签页使用 **Report a vulnerability**（GitHub 私密漏洞报告），不要提交公开 issue。详见 [SECURITY.md](SECURITY.md)。

## 完整文档（英文）

命令、配置、API 和全部局限说明请见英文 [README](README.md)。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)。
