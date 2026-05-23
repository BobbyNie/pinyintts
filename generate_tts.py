#!/usr/bin/env python3
"""
拼音 TTS 生成器 - 使用 Azure Speech Service 生成所有拼音发音的 MP3 文件。

使用方法:
    # 先跑10个样例确认效果
    python generate_tts.py --sample

    # 确认无误后生成全部
    python generate_tts.py --all

环境变量（必需）:
    AZURE_SPEECH_KEY    - Azure Speech Service 订阅密钥
    AZURE_SPEECH_REGION - 服务区域（如 eastasia, eastus, westus2 等）

可选环境变量:
    VOICE_NAME    - 语音名称，默认 zh-CN-XiaoxiaoNeural
    OUTPUT_DIR    - 输出目录，默认 mp3
    SPEECH_RATE   - 语速调整，默认 -20%（适合教学）
"""

import argparse
import json
import os
import sys
import time
from xml.sax.saxutils import escape


TONE_SAMPLE_IDS = [
    ("ba", 1), ("ba", 2), ("ba", 3), ("ba", 4), ("ba", 5),
    ("ma", 1), ("ma", 2), ("ma", 3), ("ma", 4), ("ma", 5),
]


def load_speechsdk():
    """Load Azure Speech SDK only when synthesis is about to run."""
    try:
        import azure.cognitiveservices.speech as speechsdk
    except ImportError:
        print("错误: 请先安装 Azure Speech SDK")
        print("  pip install azure-cognitiveservices-speech")
        sys.exit(1)
    return speechsdk


def load_pinyin_data(filepath="pinyin-meta.md"):
    """从 pinyin-meta.md 加载拼音数据。"""
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    start = content.index("```json\n") + len("```json\n")
    end = content.index("\n```", start)
    json_str = content[start:end]
    return json.loads(json_str)


def get_file_pinyin(pinyin):
    """将拼音转换为文件名安全格式（ü -> v）。"""
    return pinyin.replace("ü", "v")


def get_sapi_phoneme(pinyin, tone):
    """Build Azure zh-CN SAPI phoneme string from pinyin and tone."""
    return f"{get_file_pinyin(pinyin)} {tone}"


def build_ssml(char, voice_name, rate, pinyin, tone):
    """构造 SSML 请求内容。"""
    phoneme = escape(get_sapi_phoneme(pinyin, tone), {'"': "&quot;"})
    fallback_char = escape(char)
    escaped_voice_name = escape(voice_name, {'"': "&quot;"})
    escaped_rate = escape(rate, {'"': "&quot;"})
    return f'''<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="zh-CN">
  <voice name="{escaped_voice_name}">
    <prosody rate="{escaped_rate}"><phoneme alphabet="sapi" ph="{phoneme}">{fallback_char}</phoneme></prosody>
  </voice>
</speak>'''


def synthesize_to_file(synthesizer, ssml, output_path, speechsdk):
    """合成语音并保存到文件。返回 (success, error_msg)。"""
    result = synthesizer.speak_ssml_async(ssml).get()

    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        return True, None
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation = result.cancellation_details
        error_msg = f"合成取消: {cancellation.reason}"
        if cancellation.reason == speechsdk.CancellationReason.Error:
            error_msg += f" | 错误: {cancellation.error_details}"
        return False, error_msg
    else:
        return False, f"未知错误: {result.reason}"


def get_tasks(data):
    """从拼音数据中提取所有需要生成的任务列表。"""
    tasks = []
    for syllable in data["syllables"]:
        pinyin = syllable["pinyin"]
        file_pinyin = get_file_pinyin(pinyin)
        for tone_entry in syllable["tones"]:
            char = tone_entry["char"]
            if char is None:
                continue
            tone = tone_entry["tone"]
            filename = f"{file_pinyin}{tone}.mp3"
            tasks.append({
                "pinyin": pinyin,
                "tone": tone,
                "pinyin_tone": tone_entry["pinyin_tone"],
                "char": char,
                "filename": filename,
            })
    return tasks


def get_sample_tasks(tasks):
    """Return a small tone-check sample with clear Mandarin five-tone syllables."""
    by_id = {
        (task["pinyin"], task["tone"]): task
        for task in tasks
    }
    return [by_id[item_id] for item_id in TONE_SAMPLE_IDS]


def main():
    parser = argparse.ArgumentParser(description="拼音 TTS 生成器")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--sample", action="store_true",
                       help="仅生成前10个样例")
    group.add_argument("--all", action="store_true",
                       help="生成全部发音文件")
    parser.add_argument("--data", default="pinyin-meta.md",
                        help="拼音数据文件路径（默认: pinyin-meta.md）")
    parser.add_argument("--overwrite", action="store_true",
                        help="覆盖已存在的音频文件")
    args = parser.parse_args()

    # 读取配置
    speech_key = os.environ.get("AZURE_SPEECH_KEY")
    speech_region = os.environ.get("AZURE_SPEECH_REGION")

    if not speech_key or not speech_region:
        print("错误: 请设置以下环境变量:")
        print("  export AZURE_SPEECH_KEY='你的订阅密钥'")
        print("  export AZURE_SPEECH_REGION='服务区域'  # 如 eastasia, eastus")
        sys.exit(1)

    voice_name = os.environ.get("VOICE_NAME", "zh-CN-XiaoxiaoNeural")
    output_dir = os.environ.get("OUTPUT_DIR", "mp3")
    speech_rate = os.environ.get("SPEECH_RATE", "-20%")

    # 加载拼音数据
    print(f"加载拼音数据: {args.data}")
    data = load_pinyin_data(args.data)
    tasks = get_tasks(data)
    print(f"共 {len(tasks)} 个有效发音需要生成")

    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    # 确定生成范围
    if args.sample:
        tasks = get_sample_tasks(tasks)
        print(f"\n=== 样例模式: 生成五声校验样例 {len(tasks)} 个 ===\n")
    else:
        print(f"\n=== 全量模式: 生成全部 {len(tasks)} 个 ===\n")

    # 配置 Azure Speech
    speechsdk = load_speechsdk()
    speech_config = speechsdk.SpeechConfig(
        subscription=speech_key,
        region=speech_region
    )
    speech_config.set_speech_synthesis_output_format(
        speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3
    )

    # 生成音频
    success_count = 0
    fail_count = 0
    skip_count = 0

    for i, task in enumerate(tasks, 1):
        output_path = os.path.join(output_dir, task["filename"])

        # 跳过已存在的文件
        if (not args.overwrite
                and os.path.exists(output_path)
                and os.path.getsize(output_path) > 0):
            skip_count += 1
            if args.sample:
                print(f"  [{i}/{len(tasks)}] 跳过(已存在): {task['filename']}")
            continue

        # 构造 SSML
        ssml = build_ssml(
            task["char"],
            voice_name,
            speech_rate,
            task["pinyin"],
            task["tone"],
        )

        # 配置输出到文件
        audio_config = speechsdk.audio.AudioOutputConfig(filename=output_path)
        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=speech_config,
            audio_config=audio_config
        )

        # 合成
        success, error_msg = synthesize_to_file(
            synthesizer, ssml, output_path, speechsdk
        )

        if success:
            success_count += 1
            print(f"  [{i}/{len(tasks)}] ✓ {task['filename']} "
                  f"({task['pinyin_tone']} = {task['char']})")
        else:
            fail_count += 1
            print(f"  [{i}/{len(tasks)}] ✗ {task['filename']} "
                  f"({task['pinyin_tone']} = {task['char']}) - {error_msg}")

        # 简单的速率限制，避免触发 Azure 限流
        if i % 20 == 0:
            time.sleep(1)

    # 汇总
    print(f"\n=== 完成 ===")
    print(f"  成功: {success_count}")
    print(f"  失败: {fail_count}")
    print(f"  跳过: {skip_count}")
    print(f"  输出目录: {output_dir}/")

    if args.sample and success_count > 0:
        print(f"\n样例文件已生成，请检查 {output_dir}/ 目录下的文件。")
        print("确认无误后运行: python generate_tts.py --all")

    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
