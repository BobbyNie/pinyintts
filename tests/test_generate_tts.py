import importlib
import io
import os
import sys
import unittest
from types import SimpleNamespace
from unittest import mock

import generate_pinyin_meta


class GenerateTtsTaskTests(unittest.TestCase):
    def test_ssml_uses_sapi_phoneme_with_explicit_tone(self):
        generate_tts = importlib.import_module("generate_tts")

        ssml = generate_tts.build_ssml("啊", "zh-CN-XiaoxiaoNeural", "-20%", "a", 3)

        self.assertIn('<phoneme alphabet="sapi" ph="a 3">啊</phoneme>', ssml)

    def test_ssml_uses_v_for_u_umlaut_phonemes(self):
        generate_tts = importlib.import_module("generate_tts")

        ssml = generate_tts.build_ssml("绿", "zh-CN-XiaoxiaoNeural", "-20%", "lv", 4)

        self.assertIn('<phoneme alphabet="sapi" ph="lv 4">绿</phoneme>', ssml)

    def test_module_imports_without_azure_sdk_installed(self):
        sys.modules.pop("generate_tts", None)
        real_import = __import__

        def import_without_azure(name, *args, **kwargs):
            if name.startswith("azure"):
                raise ImportError("simulated missing Azure SDK")
            return real_import(name, *args, **kwargs)

        with mock.patch("builtins.__import__", side_effect=import_without_azure):
            generate_tts = importlib.import_module("generate_tts")

        self.assertTrue(hasattr(generate_tts, "get_tasks"))

    def test_tasks_include_every_representative_tone_entry(self):
        generate_tts = importlib.import_module("generate_tts")
        data = generate_pinyin_meta.generate_full_json()

        tasks = generate_tts.get_tasks(data)

        self.assertEqual(len(tasks), 1036)
        self.assertIn(
            {
                "pinyin": "den",
                "tone": 4,
                "pinyin_tone": "dèn",
                "char": "扽",
                "filename": "den4.mp3",
            },
            tasks,
        )

    def test_sample_mode_uses_clear_five_tone_syllables(self):
        generate_tts = importlib.import_module("generate_tts")
        data = generate_pinyin_meta.generate_full_json()
        tasks = generate_tts.get_tasks(data)

        sample_tasks = generate_tts.get_sample_tasks(tasks)

        self.assertEqual(
            [(task["pinyin"], task["tone"]) for task in sample_tasks],
            [
                ("ba", 1), ("ba", 2), ("ba", 3), ("ba", 4), ("ba", 5),
                ("ma", 1), ("ma", 2), ("ma", 3), ("ma", 4), ("ma", 5),
            ],
        )

    def test_sample_mode_starts_synthesis_when_azure_env_is_set(self):
        generate_tts = importlib.import_module("generate_tts")
        speech_config_instances = []

        class FakeSpeechConfig:
            def __init__(self, subscription, region):
                self.subscription = subscription
                self.region = region
                self.output_format = None
                speech_config_instances.append(self)

            def set_speech_synthesis_output_format(self, output_format):
                self.output_format = output_format

        fake_sdk = SimpleNamespace(
            SpeechConfig=FakeSpeechConfig,
            SpeechSynthesisOutputFormat=SimpleNamespace(
                Audio16Khz32KBitRateMonoMp3="mp3-format"
            ),
            audio=SimpleNamespace(AudioOutputConfig=mock.Mock()),
            SpeechSynthesizer=mock.Mock(return_value=object()),
        )

        with mock.patch.dict(
            os.environ,
            {
                "AZURE_SPEECH_KEY": "test-key",
                "AZURE_SPEECH_REGION": "eastasia",
                "OUTPUT_DIR": "mp3",
            },
        ), mock.patch.object(
            sys, "argv", ["generate_tts.py", "--sample"]
        ), mock.patch.object(
            generate_tts, "load_speechsdk", return_value=fake_sdk
        ), mock.patch.object(
            generate_tts.os, "makedirs"
        ), mock.patch.object(
            generate_tts.os.path, "exists", return_value=False
        ), mock.patch.object(
            generate_tts, "synthesize_to_file", return_value=(True, None)
        ) as synthesize, mock.patch(
            "sys.stdout", new_callable=io.StringIO
        ):
            generate_tts.main()

        self.assertEqual(len(speech_config_instances), 1)
        self.assertEqual(speech_config_instances[0].subscription, "test-key")
        self.assertEqual(speech_config_instances[0].region, "eastasia")
        self.assertEqual(speech_config_instances[0].output_format, "mp3-format")
        self.assertEqual(synthesize.call_count, 10)

    def test_overwrite_regenerates_existing_sample_files(self):
        generate_tts = importlib.import_module("generate_tts")
        fake_sdk = SimpleNamespace(
            SpeechConfig=mock.Mock(),
            SpeechSynthesisOutputFormat=SimpleNamespace(
                Audio16Khz32KBitRateMonoMp3="mp3-format"
            ),
            audio=SimpleNamespace(AudioOutputConfig=mock.Mock()),
            SpeechSynthesizer=mock.Mock(return_value=object()),
        )

        with mock.patch.dict(
            os.environ,
            {
                "AZURE_SPEECH_KEY": "test-key",
                "AZURE_SPEECH_REGION": "eastasia",
                "OUTPUT_DIR": "mp3",
            },
        ), mock.patch.object(
            sys, "argv", ["generate_tts.py", "--sample", "--overwrite"]
        ), mock.patch.object(
            generate_tts, "load_speechsdk", return_value=fake_sdk
        ), mock.patch.object(
            generate_tts.os, "makedirs"
        ), mock.patch.object(
            generate_tts.os.path, "exists", return_value=True
        ), mock.patch.object(
            generate_tts.os.path, "getsize", return_value=100
        ), mock.patch.object(
            generate_tts, "synthesize_to_file", return_value=(True, None)
        ) as synthesize, mock.patch(
            "sys.stdout", new_callable=io.StringIO
        ):
            generate_tts.main()

        self.assertEqual(synthesize.call_count, 10)


if __name__ == "__main__":
    unittest.main()
