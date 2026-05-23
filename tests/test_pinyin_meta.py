import json
import re
import unittest

import generate_pinyin_meta


CANONICAL_SYLLABLES = set(
    """
    a ba pa ma fa da ta na la ga ka ha zha cha sha za ca sa ya wa
    ai bai pai mai dai tai nai lai gai kai hai zhai chai shai zai cai sai wai
    an ban pan man fan dan tan nan lan gan kan han zhan chan shan ran zan can san yan wan
    ang bang pang mang fang dang tang nang lang gang kang hang zhang chang shang rang zang cang sang yang wang
    ao bao pao mao dao tao nao lao gao kao hao zhao chao shao rao zao cao sao yao
    e me de te ne le ge ke he zhe che she re ze ce se ye
    ei bei pei mei fei dei nei lei gei kei hei shei zei wei
    en ben pen men fen den nen gen ken hen zhen chen shen ren zen cen sen wen
    eng beng peng meng feng deng teng neng leng geng keng heng zheng cheng sheng reng zeng ceng seng weng
    er
    yi bi pi mi di ti ni li ji qi xi zhi chi shi ri zi ci si
    dia lia jia qia xia
    bian pian mian dian tian nian lian jian qian xian
    niang liang jiang qiang xiang
    biao piao miao diao tiao niao liao jiao qiao xiao
    jiong qiong xiong
    bie pie mie die tie nie lie jie qie xie
    bin pin min nin lin jin qin xin yin
    bing ping ming ding ting ning ling jing qing xing ying
    miu diu niu liu jiu qiu xiu
    o bo po mo fo lo yo wo
    dong tong nong long gong kong hong zhong chong rong zong cong song yong
    ou pou mou fou dou tou nou lou gou kou hou zhou chou shou rou zou cou sou you
    bu pu mu fu du tu nu lu gu ku hu zhu chu shu ru zu cu su wu
    nv lv ju qu xu yu
    gua kua hua zhua chua shua rua
    guai kuai huai zhuai chuai shuai
    duan tuan nuan luan guan kuan huan zhuan chuan shuan ruan zuan cuan suan
    juan quan xuan yuan
    guang kuang huang zhuang chuang shuang
    duo tuo nuo luo guo kuo huo zhuo chuo shuo ruo zuo cuo suo
    nve lve jue que xue yue
    dui tui gui kui hui zhui chui shui rui zui cui sui
    dun tun lun gun kun hun zhun chun shun run zun cun sun
    jun qun xun yun
    """.split()
)


class PinyinToneMarkTests(unittest.TestCase):
    def test_vowel_u_umlaut_takes_second_tone_mark(self):
        self.assertEqual(generate_pinyin_meta.add_tone_mark("lv", 2), "lǘ")


class GeneratedMetadataTests(unittest.TestCase):
    def test_checked_in_markdown_matches_generator_output(self):
        with open("pinyin-meta.md", encoding="utf-8") as file:
            markdown = file.read()

        match = re.search(r"```json\n(.*?)\n```", markdown, re.S)
        self.assertIsNotNone(match)

        checked_in_data = json.loads(match.group(1))
        self.assertEqual(checked_in_data, generate_pinyin_meta.generate_full_json())


class PinyinInventoryTests(unittest.TestCase):
    def setUp(self):
        self.data = generate_pinyin_meta.generate_full_json()
        self.syllables = {
            syllable["pinyin"]: syllable
            for syllable in self.data["syllables"]
        }

    def test_inventory_counts_match_documented_scope(self):
        valid_tone_entries = sum(
            1
            for syllable in self.data["syllables"]
            for tone in syllable["tones"]
            if tone["char"] is not None
        )

        self.assertEqual(len(self.data["initials"]), 23)
        self.assertEqual(
            sum(len(finals) for finals in self.data["finals"].values()),
            24,
        )
        self.assertEqual(len(self.data["whole_syllables"]), 16)
        self.assertEqual(self.data["meta"]["total_syllables"], 409)
        self.assertEqual(len(self.data["syllables"]), 409)
        self.assertEqual(valid_tone_entries, 1036)

    def test_syllable_inventory_matches_canonical_scope(self):
        self.assertEqual(set(self.syllables), CANONICAL_SYLLABLES)

    def test_audited_syllables_are_present(self):
        audited_syllables = {"den", "dia", "lo", "shei", "kei", "rua"}
        self.assertTrue(audited_syllables.issubset(self.syllables))

    def test_audited_representative_tone_characters_are_present(self):
        expected_chars = {
            ("cen", 2): "岑",
            ("chua", 1): "欻",
            ("den", 4): "扽",
            ("dia", 3): "嗲",
            ("lo", 5): "咯",
            ("nou", 4): "耨",
            ("shei", 2): "谁",
        }

        for (pinyin, tone), expected_char in expected_chars.items():
            with self.subTest(pinyin=pinyin, tone=tone):
                tone_entry = self.syllables[pinyin]["tones"][tone - 1]
                self.assertEqual(tone_entry["char"], expected_char)


if __name__ == "__main__":
    unittest.main()
