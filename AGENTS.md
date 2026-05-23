# AGENTS.md

## Cursor Cloud specific instructions

### Project Overview

**pinyintts** — 汉语拼音教学 TTS 系统。包含标准普通话所有有效拼音发音的穷举数据和 Azure Speech TTS 生成脚本。

### Key Files

- `pinyin-meta.md` — 拼音元数据（JSON in markdown, 409 syllables, 2045 tone variants, 1036 representative tone entries）
- `generate_pinyin_meta.py` — 数据生成器（可重新生成 pinyin-meta.md）
- `generate_tts.py` — Azure TTS MP3 生成脚本
- `requirements.txt` — Python 依赖（azure-cognitiveservices-speech）

### Development Environment

- **Python**: 3.12+
- **Dependencies**: `pip install -r requirements.txt`
- **Required secrets**: `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`

### Running

```bash
# Regenerate pinyin data (if needed)
python generate_pinyin_meta.py

# Generate TTS (requires Azure credentials)
python generate_tts.py --sample   # 10 samples first
python generate_tts.py --all      # then all 1036 files
```

### Notes

- File naming uses `v` for `ü` (e.g., `lv4.mp3` = lǜ)
- Tone 5 = neutral/light tone (轻声)
- The `generate_tts.py` script skips already-existing files (idempotent)
- Rate limiting: 1s pause every 20 requests to avoid Azure throttling
