# pinyintts

汉语拼音教学 TTS（Text-to-Speech）系统，穷举标准普通话所有有效拼音发音，并通过 Azure Speech Service 生成对应的 MP3 音频文件。

## 项目结构

```
├── pinyin-meta.md          # 拼音元数据（JSON格式，409个音节×5声调）
├── generate_pinyin_meta.py # 元数据生成脚本（可重新生成 pinyin-meta.md）
├── generate_tts.py         # TTS 音频生成脚本
├── requirements.txt        # Python 依赖
├── mp3/                    # 生成的音频文件目录
└── AGENTS.md               # 开发环境说明
```

## 数据说明

`pinyin-meta.md` 包含：
- **23个声母** + 辅助发音汉字 + IPA
- **24个韵母**（单韵母6 + 复韵母8 + 特殊韵母1 + 前鼻韵母5 + 后鼻韵母4）
- **16个整体认读音节**
- **409个有效拼音音节**，每个含5个声调变体（1阴平/2阳平/3上声/4去声/5轻声）
- **1036个有效发音**（有对应汉字的音节+声调组合）
- 每个音节的**拆读方式**（声母+介音+韵母的分解教学法）

## 使用方法

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 设置 Azure Speech 凭据

```bash
export AZURE_SPEECH_KEY='你的订阅密钥'
export AZURE_SPEECH_REGION='eastasia'  # 或 eastus, westus2 等
```

### 3. 先跑10个样例确认

```bash
python generate_tts.py --sample
```

样例模式会生成 `ba1`-`ba5`、`ma1`-`ma5` 这类五声更清晰的校验音频；单独的 `a/o` 属于语气词/单韵母，Azure 神经语音可能会按自然语气处理，不适合作为第一轮声调验收样本。

### 4. 确认无误后生成全部

```bash
python generate_tts.py --all
```

如果已经生成过音频并需要重跑，请加 `--overwrite` 覆盖旧文件：

```bash
python generate_tts.py --sample --overwrite
python generate_tts.py --all --overwrite
```

### 可选配置

```bash
export VOICE_NAME='zh-CN-XiaoxiaoNeural'  # 语音（默认女声）
export OUTPUT_DIR='mp3'                    # 输出目录
export SPEECH_RATE='-20%'                  # 语速（负值=慢速，适合教学）
```

脚本会用 Azure SSML 的 `phoneme alphabet="sapi"` 显式指定普通话拼音和声调，例如 `a 1`、`a 2`、`lv 4`，避免同一个汉字按默认读音合成成同一个调。

## 输出文件命名

格式：`{拼音}{声调}.mp3`

| 示例 | 说明 |
|------|------|
| `a1.mp3` | ā（阿） |
| `ma3.mp3` | mǎ（马） |
| `lv4.mp3` | lǜ（绿），ü 用 v 表示 |
| `zhi1.mp3` | zhī（知） |
| `ba5.mp3` | ba（吧，轻声） |
| `den4.mp3` | dèn（扽） |
| `shei2.mp3` | shéi（谁） |

## 可用语音列表（推荐）

| 语音名 | 说明 |
|--------|------|
| `zh-CN-XiaoxiaoNeural` | 女声，标准清晰（默认） |
| `zh-CN-YunxiNeural` | 男声，自然 |
| `zh-CN-XiaoyiNeural` | 女声，温柔 |
| `zh-CN-YunjianNeural` | 男声，播音风格 |
