# S1 · 底部三倍量突破

研究首板前的放量突破，保留原始基线、离线公式及历史信号复核。

| 版本或快照日 | 状态 | 文件 |
|---|---|---|
| V4.3.2 | 冻结测试版，默认导出 | [密文](prompts/s1/v4.3.2/prompt.enc) · [元数据](prompts/s1/v4.3.2/metadata.json) |
| 1.2 | 原执行版 | [密文](prompts/s1/v1.2/prompt.enc) · [元数据](prompts/s1/v1.2/metadata.json) |
| 1.1 | 历史基线 | [密文](prompts/s1/v1.1/prompt.enc) · [元数据](prompts/s1/v1.1/metadata.json) |

V4.3.2 沿用本次研究的统一版本号。此次归档保留旧版与基线，不变更执行程序或定时任务。

## 项目范围

[基线说明](docs/s1/README.md) · [历史复核](research/s1/20261209/REPORT.md) · [实现快照](archives/s1/2026-12-03/README.md)

以下命令使用合成数据运行离线公式。完整历史流程另外依赖原始证据包。

```bash
python3 -m s1_baseline verify
python3 -m s1_baseline core --input examples/s1/synthetic_input.json --out output/s1_core.json
```

## 本地使用

需要 Python 3.10 或以上版本。先检查密文完整性并运行测试。项目只收录 S1。研究结果与实际成交收益分开记录。

```bash
python3 prompt_vault.py verify
python3 -m unittest discover -s tests
```

持钥者可在可信电脑上离线解密。以下命令默认只导出当前版本。需要历史版本时追加 `--history`。输出目录必须位于仓库外且尚不存在。密钥由持有人单独保管，请勿提交密钥、解密文本或明文差异。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install cryptography
.venv/bin/python prompt_vault.py unlock --key "$HOME/Downloads/SignalLab-Recovery-Key.txt" --out "$HOME/SignalLab-S1"
```

[版本索引](prompts/registry.json)按原文 SHA-256 区分版本。原文未变时沿用已有密文，版本目录路径参与认证。不要移动密文或重复使用 nonce。此项目采用独立提交历史。
