# 汉语拼音发音穷举表

> 本文件包含标准普通话所有有效拼音音节的完整穷举，用于拼音教学 TTS 系统。
> 文件名中 ü 用 v 表示（如 lv, nv）。声调用数字1-5表示（5=轻声）。

```json
{
  "meta": {
    "description": "标准普通话拼音发音穷举表",
    "version": "1.0",
    "total_syllables": 409,
    "tone_legend": {
      "1": "阴平（第一声）ˉ",
      "2": "阳平（第二声）ˊ",
      "3": "上声（第三声）ˇ",
      "4": "去声（第四声）ˋ",
      "5": "轻声"
    },
    "file_naming": "拼音+声调数字.mp3，如 a1.mp3, ma3.mp3, lv4.mp3（ü用v表示）"
  },
  "initials": [
    {
      "id": "b",
      "name": "玻",
      "ipa": "p"
    },
    {
      "id": "p",
      "name": "坡",
      "ipa": "pʰ"
    },
    {
      "id": "m",
      "name": "摸",
      "ipa": "m"
    },
    {
      "id": "f",
      "name": "佛",
      "ipa": "f"
    },
    {
      "id": "d",
      "name": "得",
      "ipa": "t"
    },
    {
      "id": "t",
      "name": "特",
      "ipa": "tʰ"
    },
    {
      "id": "n",
      "name": "讷",
      "ipa": "n"
    },
    {
      "id": "l",
      "name": "勒",
      "ipa": "l"
    },
    {
      "id": "g",
      "name": "哥",
      "ipa": "k"
    },
    {
      "id": "k",
      "name": "科",
      "ipa": "kʰ"
    },
    {
      "id": "h",
      "name": "喝",
      "ipa": "x"
    },
    {
      "id": "j",
      "name": "基",
      "ipa": "tɕ"
    },
    {
      "id": "q",
      "name": "欺",
      "ipa": "tɕʰ"
    },
    {
      "id": "x",
      "name": "希",
      "ipa": "ɕ"
    },
    {
      "id": "zh",
      "name": "知",
      "ipa": "ʈʂ"
    },
    {
      "id": "ch",
      "name": "吃",
      "ipa": "ʈʂʰ"
    },
    {
      "id": "sh",
      "name": "诗",
      "ipa": "ʂ"
    },
    {
      "id": "r",
      "name": "日",
      "ipa": "ʐ"
    },
    {
      "id": "z",
      "name": "资",
      "ipa": "ts"
    },
    {
      "id": "c",
      "name": "次",
      "ipa": "tsʰ"
    },
    {
      "id": "s",
      "name": "思",
      "ipa": "s"
    },
    {
      "id": "y",
      "name": "衣",
      "ipa": "j"
    },
    {
      "id": "w",
      "name": "乌",
      "ipa": "w"
    }
  ],
  "finals": {
    "single": [
      {
        "id": "a",
        "name": "啊",
        "ipa": "a"
      },
      {
        "id": "o",
        "name": "喔",
        "ipa": "o"
      },
      {
        "id": "e",
        "name": "鹅",
        "ipa": "ɤ"
      },
      {
        "id": "i",
        "name": "衣",
        "ipa": "i"
      },
      {
        "id": "u",
        "name": "乌",
        "ipa": "u"
      },
      {
        "id": "ü",
        "name": "迂",
        "ipa": "y",
        "file_id": "v"
      }
    ],
    "compound": [
      {
        "id": "ai",
        "name": "哀",
        "ipa": "ai"
      },
      {
        "id": "ei",
        "name": "诶",
        "ipa": "ei"
      },
      {
        "id": "ui",
        "display": "uei",
        "name": "威",
        "ipa": "uei"
      },
      {
        "id": "ao",
        "name": "熬",
        "ipa": "au"
      },
      {
        "id": "ou",
        "name": "欧",
        "ipa": "ou"
      },
      {
        "id": "iu",
        "display": "iou",
        "name": "优",
        "ipa": "iou"
      },
      {
        "id": "ie",
        "name": "耶",
        "ipa": "ie"
      },
      {
        "id": "üe",
        "name": "约",
        "ipa": "ye",
        "file_id": "ve"
      }
    ],
    "special": [
      {
        "id": "er",
        "name": "耳",
        "ipa": "ɚ"
      }
    ],
    "nasal_front": [
      {
        "id": "an",
        "name": "安",
        "ipa": "an"
      },
      {
        "id": "en",
        "name": "恩",
        "ipa": "ən"
      },
      {
        "id": "in",
        "name": "因",
        "ipa": "in"
      },
      {
        "id": "un",
        "display": "uen",
        "name": "温",
        "ipa": "uən"
      },
      {
        "id": "ün",
        "name": "晕",
        "ipa": "yn",
        "file_id": "vn"
      }
    ],
    "nasal_back": [
      {
        "id": "ang",
        "name": "昂",
        "ipa": "aŋ"
      },
      {
        "id": "eng",
        "name": "鞥",
        "ipa": "əŋ"
      },
      {
        "id": "ing",
        "name": "英",
        "ipa": "iŋ"
      },
      {
        "id": "ong",
        "name": "翁",
        "ipa": "uŋ"
      }
    ]
  },
  "whole_syllables": [
    {
      "id": "zhi",
      "char": "知",
      "note": "zh+特殊韵母-i"
    },
    {
      "id": "chi",
      "char": "吃",
      "note": "ch+特殊韵母-i"
    },
    {
      "id": "shi",
      "char": "诗",
      "note": "sh+特殊韵母-i"
    },
    {
      "id": "ri",
      "char": "日",
      "note": "r+特殊韵母-i"
    },
    {
      "id": "zi",
      "char": "资",
      "note": "z+特殊韵母-i"
    },
    {
      "id": "ci",
      "char": "次",
      "note": "c+特殊韵母-i"
    },
    {
      "id": "si",
      "char": "思",
      "note": "s+特殊韵母-i"
    },
    {
      "id": "yi",
      "char": "衣",
      "note": "零声母+i"
    },
    {
      "id": "wu",
      "char": "乌",
      "note": "零声母+u"
    },
    {
      "id": "yu",
      "char": "鱼",
      "note": "零声母+ü"
    },
    {
      "id": "ye",
      "char": "叶",
      "note": "零声母+ie"
    },
    {
      "id": "yue",
      "char": "月",
      "note": "零声母+üe"
    },
    {
      "id": "yuan",
      "char": "圆",
      "note": "零声母+üan"
    },
    {
      "id": "yin",
      "char": "因",
      "note": "零声母+in"
    },
    {
      "id": "yun",
      "char": "云",
      "note": "零声母+ün"
    },
    {
      "id": "ying",
      "char": "鹰",
      "note": "零声母+ing"
    }
  ],
  "syllables": [
    {
      "pinyin": "a",
      "initial": "",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ā",
          "char": "阿"
        },
        {
          "tone": 2,
          "pinyin_tone": "á",
          "char": "啊"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǎ",
          "char": "啊"
        },
        {
          "tone": 4,
          "pinyin_tone": "à",
          "char": "啊"
        },
        {
          "tone": 5,
          "pinyin_tone": "a",
          "char": "啊"
        }
      ],
      "decomposition": {
        "parts": [
          "a"
        ],
        "auxiliary_chars": [
          "啊"
        ],
        "blend_method": "啊"
      }
    },
    {
      "pinyin": "o",
      "initial": "",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ō",
          "char": "噢"
        },
        {
          "tone": 2,
          "pinyin_tone": "ó",
          "char": "哦"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǒ",
          "char": "哦"
        },
        {
          "tone": 4,
          "pinyin_tone": "ò",
          "char": "哦"
        },
        {
          "tone": 5,
          "pinyin_tone": "o",
          "char": "哦"
        }
      ],
      "decomposition": {
        "parts": [
          "o"
        ],
        "auxiliary_chars": [
          "喔"
        ],
        "blend_method": "喔"
      }
    },
    {
      "pinyin": "e",
      "initial": "",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ē",
          "char": "鹅"
        },
        {
          "tone": 2,
          "pinyin_tone": "é",
          "char": "额"
        },
        {
          "tone": 3,
          "pinyin_tone": "ě",
          "char": "恶"
        },
        {
          "tone": 4,
          "pinyin_tone": "è",
          "char": "饿"
        },
        {
          "tone": 5,
          "pinyin_tone": "e",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "e"
        ],
        "auxiliary_chars": [
          "鹅"
        ],
        "blend_method": "鹅"
      }
    },
    {
      "pinyin": "ai",
      "initial": "",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "āi",
          "char": "哀"
        },
        {
          "tone": 2,
          "pinyin_tone": "ái",
          "char": "挨"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǎi",
          "char": "矮"
        },
        {
          "tone": 4,
          "pinyin_tone": "ài",
          "char": "爱"
        },
        {
          "tone": 5,
          "pinyin_tone": "ai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ai"
        ],
        "auxiliary_chars": [
          "哀"
        ],
        "blend_method": "哀"
      }
    },
    {
      "pinyin": "ei",
      "initial": "",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ēi",
          "char": "诶"
        },
        {
          "tone": 2,
          "pinyin_tone": "éi",
          "char": "诶"
        },
        {
          "tone": 3,
          "pinyin_tone": "ěi",
          "char": "诶"
        },
        {
          "tone": 4,
          "pinyin_tone": "èi",
          "char": "诶"
        },
        {
          "tone": 5,
          "pinyin_tone": "ei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ei"
        ],
        "auxiliary_chars": [
          "诶"
        ],
        "blend_method": "诶"
      }
    },
    {
      "pinyin": "ao",
      "initial": "",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "āo",
          "char": "熬"
        },
        {
          "tone": 2,
          "pinyin_tone": "áo",
          "char": "熬"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǎo",
          "char": "袄"
        },
        {
          "tone": 4,
          "pinyin_tone": "ào",
          "char": "奥"
        },
        {
          "tone": 5,
          "pinyin_tone": "ao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ao"
        ],
        "auxiliary_chars": [
          "熬"
        ],
        "blend_method": "熬"
      }
    },
    {
      "pinyin": "ou",
      "initial": "",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ōu",
          "char": "欧"
        },
        {
          "tone": 2,
          "pinyin_tone": "óu",
          "char": "偶"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǒu",
          "char": "偶"
        },
        {
          "tone": 4,
          "pinyin_tone": "òu",
          "char": "呕"
        },
        {
          "tone": 5,
          "pinyin_tone": "ou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ou"
        ],
        "auxiliary_chars": [
          "欧"
        ],
        "blend_method": "欧"
      }
    },
    {
      "pinyin": "an",
      "initial": "",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ān",
          "char": "安"
        },
        {
          "tone": 2,
          "pinyin_tone": "án",
          "char": "安"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǎn",
          "char": "俺"
        },
        {
          "tone": 4,
          "pinyin_tone": "àn",
          "char": "暗"
        },
        {
          "tone": 5,
          "pinyin_tone": "an",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "an"
        ],
        "auxiliary_chars": [
          "安"
        ],
        "blend_method": "安"
      }
    },
    {
      "pinyin": "en",
      "initial": "",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ēn",
          "char": "恩"
        },
        {
          "tone": 2,
          "pinyin_tone": "én",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "èn",
          "char": "摁"
        },
        {
          "tone": 5,
          "pinyin_tone": "en",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "en"
        ],
        "auxiliary_chars": [
          "恩"
        ],
        "blend_method": "恩"
      }
    },
    {
      "pinyin": "ang",
      "initial": "",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "āng",
          "char": "肮"
        },
        {
          "tone": 2,
          "pinyin_tone": "áng",
          "char": "昂"
        },
        {
          "tone": 3,
          "pinyin_tone": "ǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "àng",
          "char": "盎"
        },
        {
          "tone": 5,
          "pinyin_tone": "ang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ang"
        ],
        "auxiliary_chars": [
          "昂"
        ],
        "blend_method": "昂"
      }
    },
    {
      "pinyin": "eng",
      "initial": "",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ēng",
          "char": "鞥"
        },
        {
          "tone": 2,
          "pinyin_tone": "éng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "èng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "eng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "eng"
        ],
        "auxiliary_chars": [
          "鞥"
        ],
        "blend_method": "鞥"
      }
    },
    {
      "pinyin": "er",
      "initial": "",
      "final": "er",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ēr",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ér",
          "char": "儿"
        },
        {
          "tone": 3,
          "pinyin_tone": "ěr",
          "char": "耳"
        },
        {
          "tone": 4,
          "pinyin_tone": "èr",
          "char": "二"
        },
        {
          "tone": 5,
          "pinyin_tone": "er",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "er"
        ],
        "auxiliary_chars": [
          "耳"
        ],
        "blend_method": "耳"
      }
    },
    {
      "pinyin": "yi",
      "initial": "y",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yī",
          "char": "一"
        },
        {
          "tone": 2,
          "pinyin_tone": "yí",
          "char": "移"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǐ",
          "char": "以"
        },
        {
          "tone": 4,
          "pinyin_tone": "yì",
          "char": "义"
        },
        {
          "tone": 5,
          "pinyin_tone": "yi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "i"
        ],
        "auxiliary_chars": [
          "衣",
          "衣"
        ],
        "blend_method": "衣衣 → yi"
      }
    },
    {
      "pinyin": "ya",
      "initial": "y",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yā",
          "char": "鸭"
        },
        {
          "tone": 2,
          "pinyin_tone": "yá",
          "char": "牙"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǎ",
          "char": "哑"
        },
        {
          "tone": 4,
          "pinyin_tone": "yà",
          "char": "亚"
        },
        {
          "tone": 5,
          "pinyin_tone": "ya",
          "char": "呀"
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "a"
        ],
        "auxiliary_chars": [
          "衣",
          "啊"
        ],
        "blend_method": "衣啊 → ya"
      }
    },
    {
      "pinyin": "yo",
      "initial": "y",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yō",
          "char": "哟"
        },
        {
          "tone": 2,
          "pinyin_tone": "yó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "yǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "yò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "yo",
          "char": "哟"
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "o"
        ],
        "auxiliary_chars": [
          "衣",
          "喔"
        ],
        "blend_method": "衣喔 → yo"
      }
    },
    {
      "pinyin": "ye",
      "initial": "y",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yē",
          "char": "耶"
        },
        {
          "tone": 2,
          "pinyin_tone": "yé",
          "char": "爷"
        },
        {
          "tone": 3,
          "pinyin_tone": "yě",
          "char": "也"
        },
        {
          "tone": 4,
          "pinyin_tone": "yè",
          "char": "叶"
        },
        {
          "tone": 5,
          "pinyin_tone": "ye",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "e"
        ],
        "auxiliary_chars": [
          "衣",
          "鹅"
        ],
        "blend_method": "衣鹅 → ye"
      }
    },
    {
      "pinyin": "yao",
      "initial": "y",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yāo",
          "char": "腰"
        },
        {
          "tone": 2,
          "pinyin_tone": "yáo",
          "char": "摇"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǎo",
          "char": "咬"
        },
        {
          "tone": 4,
          "pinyin_tone": "yào",
          "char": "要"
        },
        {
          "tone": 5,
          "pinyin_tone": "yao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ao"
        ],
        "auxiliary_chars": [
          "衣",
          "熬"
        ],
        "blend_method": "衣熬 → yao"
      }
    },
    {
      "pinyin": "you",
      "initial": "y",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yōu",
          "char": "优"
        },
        {
          "tone": 2,
          "pinyin_tone": "yóu",
          "char": "由"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǒu",
          "char": "有"
        },
        {
          "tone": 4,
          "pinyin_tone": "yòu",
          "char": "又"
        },
        {
          "tone": 5,
          "pinyin_tone": "you",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ou"
        ],
        "auxiliary_chars": [
          "衣",
          "欧"
        ],
        "blend_method": "衣欧 → you"
      }
    },
    {
      "pinyin": "yan",
      "initial": "y",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yān",
          "char": "烟"
        },
        {
          "tone": 2,
          "pinyin_tone": "yán",
          "char": "言"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǎn",
          "char": "眼"
        },
        {
          "tone": 4,
          "pinyin_tone": "yàn",
          "char": "燕"
        },
        {
          "tone": 5,
          "pinyin_tone": "yan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "an"
        ],
        "auxiliary_chars": [
          "衣",
          "安"
        ],
        "blend_method": "衣安 → yan"
      }
    },
    {
      "pinyin": "yin",
      "initial": "y",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yīn",
          "char": "音"
        },
        {
          "tone": 2,
          "pinyin_tone": "yín",
          "char": "银"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǐn",
          "char": "引"
        },
        {
          "tone": 4,
          "pinyin_tone": "yìn",
          "char": "印"
        },
        {
          "tone": 5,
          "pinyin_tone": "yin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "in"
        ],
        "auxiliary_chars": [
          "衣",
          "因"
        ],
        "blend_method": "衣因 → yin"
      }
    },
    {
      "pinyin": "yang",
      "initial": "y",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yāng",
          "char": "央"
        },
        {
          "tone": 2,
          "pinyin_tone": "yáng",
          "char": "阳"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǎng",
          "char": "养"
        },
        {
          "tone": 4,
          "pinyin_tone": "yàng",
          "char": "样"
        },
        {
          "tone": 5,
          "pinyin_tone": "yang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ang"
        ],
        "auxiliary_chars": [
          "衣",
          "昂"
        ],
        "blend_method": "衣昂 → yang"
      }
    },
    {
      "pinyin": "ying",
      "initial": "y",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yīng",
          "char": "鹰"
        },
        {
          "tone": 2,
          "pinyin_tone": "yíng",
          "char": "营"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǐng",
          "char": "影"
        },
        {
          "tone": 4,
          "pinyin_tone": "yìng",
          "char": "硬"
        },
        {
          "tone": 5,
          "pinyin_tone": "ying",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ing"
        ],
        "auxiliary_chars": [
          "衣",
          "英"
        ],
        "blend_method": "衣英 → ying"
      }
    },
    {
      "pinyin": "yong",
      "initial": "y",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yōng",
          "char": "拥"
        },
        {
          "tone": 2,
          "pinyin_tone": "yóng",
          "char": "永"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǒng",
          "char": "勇"
        },
        {
          "tone": 4,
          "pinyin_tone": "yòng",
          "char": "用"
        },
        {
          "tone": 5,
          "pinyin_tone": "yong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ong"
        ],
        "auxiliary_chars": [
          "衣",
          "翁"
        ],
        "blend_method": "衣翁 → yong"
      }
    },
    {
      "pinyin": "yu",
      "initial": "y",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yū",
          "char": "迂"
        },
        {
          "tone": 2,
          "pinyin_tone": "yú",
          "char": "鱼"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǔ",
          "char": "雨"
        },
        {
          "tone": 4,
          "pinyin_tone": "yù",
          "char": "玉"
        },
        {
          "tone": 5,
          "pinyin_tone": "yu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "u"
        ],
        "auxiliary_chars": [
          "衣",
          "乌"
        ],
        "blend_method": "衣乌 → yu"
      }
    },
    {
      "pinyin": "yue",
      "initial": "y",
      "final": "ue",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yuē",
          "char": "约"
        },
        {
          "tone": 2,
          "pinyin_tone": "yué",
          "char": "月"
        },
        {
          "tone": 3,
          "pinyin_tone": "yuě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "yuè",
          "char": "越"
        },
        {
          "tone": 5,
          "pinyin_tone": "yue",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "ue"
        ],
        "auxiliary_chars": [
          "衣",
          "约"
        ],
        "blend_method": "衣约 → yue"
      }
    },
    {
      "pinyin": "yuan",
      "initial": "y",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yuān",
          "char": "冤"
        },
        {
          "tone": 2,
          "pinyin_tone": "yuán",
          "char": "圆"
        },
        {
          "tone": 3,
          "pinyin_tone": "yuǎn",
          "char": "远"
        },
        {
          "tone": 4,
          "pinyin_tone": "yuàn",
          "char": "院"
        },
        {
          "tone": 5,
          "pinyin_tone": "yuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "uan"
        ],
        "auxiliary_chars": [
          "衣",
          "弯"
        ],
        "blend_method": "衣弯 → yuan"
      }
    },
    {
      "pinyin": "yun",
      "initial": "y",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "yūn",
          "char": "晕"
        },
        {
          "tone": 2,
          "pinyin_tone": "yún",
          "char": "云"
        },
        {
          "tone": 3,
          "pinyin_tone": "yǔn",
          "char": "允"
        },
        {
          "tone": 4,
          "pinyin_tone": "yùn",
          "char": "运"
        },
        {
          "tone": 5,
          "pinyin_tone": "yun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "y",
          "un"
        ],
        "auxiliary_chars": [
          "衣",
          "温"
        ],
        "blend_method": "衣温 → yun"
      }
    },
    {
      "pinyin": "wu",
      "initial": "w",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wū",
          "char": "乌"
        },
        {
          "tone": 2,
          "pinyin_tone": "wú",
          "char": "无"
        },
        {
          "tone": 3,
          "pinyin_tone": "wǔ",
          "char": "五"
        },
        {
          "tone": 4,
          "pinyin_tone": "wù",
          "char": "物"
        },
        {
          "tone": 5,
          "pinyin_tone": "wu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "u"
        ],
        "auxiliary_chars": [
          "乌",
          "乌"
        ],
        "blend_method": "乌乌 → wu"
      }
    },
    {
      "pinyin": "wa",
      "initial": "w",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wā",
          "char": "蛙"
        },
        {
          "tone": 2,
          "pinyin_tone": "wá",
          "char": "娃"
        },
        {
          "tone": 3,
          "pinyin_tone": "wǎ",
          "char": "瓦"
        },
        {
          "tone": 4,
          "pinyin_tone": "wà",
          "char": "袜"
        },
        {
          "tone": 5,
          "pinyin_tone": "wa",
          "char": "哇"
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "a"
        ],
        "auxiliary_chars": [
          "乌",
          "啊"
        ],
        "blend_method": "乌啊 → wa"
      }
    },
    {
      "pinyin": "wo",
      "initial": "w",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wō",
          "char": "窝"
        },
        {
          "tone": 2,
          "pinyin_tone": "wó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "wǒ",
          "char": "我"
        },
        {
          "tone": 4,
          "pinyin_tone": "wò",
          "char": "卧"
        },
        {
          "tone": 5,
          "pinyin_tone": "wo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "o"
        ],
        "auxiliary_chars": [
          "乌",
          "喔"
        ],
        "blend_method": "乌喔 → wo"
      }
    },
    {
      "pinyin": "wai",
      "initial": "w",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wāi",
          "char": "歪"
        },
        {
          "tone": 2,
          "pinyin_tone": "wái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "wǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "wài",
          "char": "外"
        },
        {
          "tone": 5,
          "pinyin_tone": "wai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "ai"
        ],
        "auxiliary_chars": [
          "乌",
          "哀"
        ],
        "blend_method": "乌哀 → wai"
      }
    },
    {
      "pinyin": "wei",
      "initial": "w",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wēi",
          "char": "威"
        },
        {
          "tone": 2,
          "pinyin_tone": "wéi",
          "char": "为"
        },
        {
          "tone": 3,
          "pinyin_tone": "wěi",
          "char": "伟"
        },
        {
          "tone": 4,
          "pinyin_tone": "wèi",
          "char": "位"
        },
        {
          "tone": 5,
          "pinyin_tone": "wei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "ei"
        ],
        "auxiliary_chars": [
          "乌",
          "诶"
        ],
        "blend_method": "乌诶 → wei"
      }
    },
    {
      "pinyin": "wan",
      "initial": "w",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wān",
          "char": "弯"
        },
        {
          "tone": 2,
          "pinyin_tone": "wán",
          "char": "完"
        },
        {
          "tone": 3,
          "pinyin_tone": "wǎn",
          "char": "晚"
        },
        {
          "tone": 4,
          "pinyin_tone": "wàn",
          "char": "万"
        },
        {
          "tone": 5,
          "pinyin_tone": "wan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "an"
        ],
        "auxiliary_chars": [
          "乌",
          "安"
        ],
        "blend_method": "乌安 → wan"
      }
    },
    {
      "pinyin": "wen",
      "initial": "w",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wēn",
          "char": "温"
        },
        {
          "tone": 2,
          "pinyin_tone": "wén",
          "char": "文"
        },
        {
          "tone": 3,
          "pinyin_tone": "wěn",
          "char": "稳"
        },
        {
          "tone": 4,
          "pinyin_tone": "wèn",
          "char": "问"
        },
        {
          "tone": 5,
          "pinyin_tone": "wen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "en"
        ],
        "auxiliary_chars": [
          "乌",
          "恩"
        ],
        "blend_method": "乌恩 → wen"
      }
    },
    {
      "pinyin": "wang",
      "initial": "w",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wāng",
          "char": "汪"
        },
        {
          "tone": 2,
          "pinyin_tone": "wáng",
          "char": "王"
        },
        {
          "tone": 3,
          "pinyin_tone": "wǎng",
          "char": "往"
        },
        {
          "tone": 4,
          "pinyin_tone": "wàng",
          "char": "望"
        },
        {
          "tone": 5,
          "pinyin_tone": "wang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "ang"
        ],
        "auxiliary_chars": [
          "乌",
          "昂"
        ],
        "blend_method": "乌昂 → wang"
      }
    },
    {
      "pinyin": "weng",
      "initial": "w",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "wēng",
          "char": "翁"
        },
        {
          "tone": 2,
          "pinyin_tone": "wéng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "wěng",
          "char": "蕹"
        },
        {
          "tone": 4,
          "pinyin_tone": "wèng",
          "char": "瓮"
        },
        {
          "tone": 5,
          "pinyin_tone": "weng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "w",
          "eng"
        ],
        "auxiliary_chars": [
          "乌",
          "鞥"
        ],
        "blend_method": "乌鞥 → weng"
      }
    },
    {
      "pinyin": "ba",
      "initial": "b",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bā",
          "char": "八"
        },
        {
          "tone": 2,
          "pinyin_tone": "bá",
          "char": "拔"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǎ",
          "char": "把"
        },
        {
          "tone": 4,
          "pinyin_tone": "bà",
          "char": "爸"
        },
        {
          "tone": 5,
          "pinyin_tone": "ba",
          "char": "吧"
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "a"
        ],
        "auxiliary_chars": [
          "玻",
          "啊"
        ],
        "blend_method": "玻啊 → ba"
      }
    },
    {
      "pinyin": "bo",
      "initial": "b",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bō",
          "char": "波"
        },
        {
          "tone": 2,
          "pinyin_tone": "bó",
          "char": "博"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǒ",
          "char": "簸"
        },
        {
          "tone": 4,
          "pinyin_tone": "bò",
          "char": "柏"
        },
        {
          "tone": 5,
          "pinyin_tone": "bo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "o"
        ],
        "auxiliary_chars": [
          "玻",
          "喔"
        ],
        "blend_method": "玻喔 → bo"
      }
    },
    {
      "pinyin": "bai",
      "initial": "b",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bāi",
          "char": "掰"
        },
        {
          "tone": 2,
          "pinyin_tone": "bái",
          "char": "白"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǎi",
          "char": "百"
        },
        {
          "tone": 4,
          "pinyin_tone": "bài",
          "char": "败"
        },
        {
          "tone": 5,
          "pinyin_tone": "bai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "ai"
        ],
        "auxiliary_chars": [
          "玻",
          "哀"
        ],
        "blend_method": "玻哀 → bai"
      }
    },
    {
      "pinyin": "bei",
      "initial": "b",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bēi",
          "char": "杯"
        },
        {
          "tone": 2,
          "pinyin_tone": "béi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "běi",
          "char": "北"
        },
        {
          "tone": 4,
          "pinyin_tone": "bèi",
          "char": "被"
        },
        {
          "tone": 5,
          "pinyin_tone": "bei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "ei"
        ],
        "auxiliary_chars": [
          "玻",
          "诶"
        ],
        "blend_method": "玻诶 → bei"
      }
    },
    {
      "pinyin": "bao",
      "initial": "b",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bāo",
          "char": "包"
        },
        {
          "tone": 2,
          "pinyin_tone": "báo",
          "char": "薄"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǎo",
          "char": "宝"
        },
        {
          "tone": 4,
          "pinyin_tone": "bào",
          "char": "报"
        },
        {
          "tone": 5,
          "pinyin_tone": "bao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "ao"
        ],
        "auxiliary_chars": [
          "玻",
          "熬"
        ],
        "blend_method": "玻熬 → bao"
      }
    },
    {
      "pinyin": "ban",
      "initial": "b",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bān",
          "char": "班"
        },
        {
          "tone": 2,
          "pinyin_tone": "bán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "bǎn",
          "char": "板"
        },
        {
          "tone": 4,
          "pinyin_tone": "bàn",
          "char": "半"
        },
        {
          "tone": 5,
          "pinyin_tone": "ban",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "an"
        ],
        "auxiliary_chars": [
          "玻",
          "安"
        ],
        "blend_method": "玻安 → ban"
      }
    },
    {
      "pinyin": "ben",
      "initial": "b",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bēn",
          "char": "奔"
        },
        {
          "tone": 2,
          "pinyin_tone": "bén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "běn",
          "char": "本"
        },
        {
          "tone": 4,
          "pinyin_tone": "bèn",
          "char": "笨"
        },
        {
          "tone": 5,
          "pinyin_tone": "ben",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "en"
        ],
        "auxiliary_chars": [
          "玻",
          "恩"
        ],
        "blend_method": "玻恩 → ben"
      }
    },
    {
      "pinyin": "bang",
      "initial": "b",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bāng",
          "char": "帮"
        },
        {
          "tone": 2,
          "pinyin_tone": "báng",
          "char": "膀"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǎng",
          "char": "绑"
        },
        {
          "tone": 4,
          "pinyin_tone": "bàng",
          "char": "棒"
        },
        {
          "tone": 5,
          "pinyin_tone": "bang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "ang"
        ],
        "auxiliary_chars": [
          "玻",
          "昂"
        ],
        "blend_method": "玻昂 → bang"
      }
    },
    {
      "pinyin": "beng",
      "initial": "b",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bēng",
          "char": "崩"
        },
        {
          "tone": 2,
          "pinyin_tone": "béng",
          "char": "甭"
        },
        {
          "tone": 3,
          "pinyin_tone": "běng",
          "char": "绷"
        },
        {
          "tone": 4,
          "pinyin_tone": "bèng",
          "char": "蹦"
        },
        {
          "tone": 5,
          "pinyin_tone": "beng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "eng"
        ],
        "auxiliary_chars": [
          "玻",
          "鞥"
        ],
        "blend_method": "玻鞥 → beng"
      }
    },
    {
      "pinyin": "bi",
      "initial": "b",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bī",
          "char": "逼"
        },
        {
          "tone": 2,
          "pinyin_tone": "bí",
          "char": "鼻"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǐ",
          "char": "比"
        },
        {
          "tone": 4,
          "pinyin_tone": "bì",
          "char": "必"
        },
        {
          "tone": 5,
          "pinyin_tone": "bi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "i"
        ],
        "auxiliary_chars": [
          "玻",
          "衣"
        ],
        "blend_method": "玻衣 → bi"
      }
    },
    {
      "pinyin": "bie",
      "initial": "b",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "biē",
          "char": "鳖"
        },
        {
          "tone": 2,
          "pinyin_tone": "bié",
          "char": "别"
        },
        {
          "tone": 3,
          "pinyin_tone": "biě",
          "char": "瘪"
        },
        {
          "tone": 4,
          "pinyin_tone": "biè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "bie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "玻",
          "衣",
          "鹅"
        ],
        "blend_method": "玻衣鹅 → bie"
      }
    },
    {
      "pinyin": "biao",
      "initial": "b",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "biāo",
          "char": "标"
        },
        {
          "tone": 2,
          "pinyin_tone": "biáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "biǎo",
          "char": "表"
        },
        {
          "tone": 4,
          "pinyin_tone": "biào",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "biao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "玻",
          "衣",
          "熬"
        ],
        "blend_method": "玻衣熬 → biao"
      }
    },
    {
      "pinyin": "bian",
      "initial": "b",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "biān",
          "char": "边"
        },
        {
          "tone": 2,
          "pinyin_tone": "bián",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "biǎn",
          "char": "扁"
        },
        {
          "tone": 4,
          "pinyin_tone": "biàn",
          "char": "变"
        },
        {
          "tone": 5,
          "pinyin_tone": "bian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "玻",
          "衣",
          "安"
        ],
        "blend_method": "玻衣安 → bian"
      }
    },
    {
      "pinyin": "bin",
      "initial": "b",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bīn",
          "char": "宾"
        },
        {
          "tone": 2,
          "pinyin_tone": "bín",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "bǐn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "bìn",
          "char": "鬓"
        },
        {
          "tone": 5,
          "pinyin_tone": "bin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "in"
        ],
        "auxiliary_chars": [
          "玻",
          "因"
        ],
        "blend_method": "玻因 → bin"
      }
    },
    {
      "pinyin": "bing",
      "initial": "b",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bīng",
          "char": "冰"
        },
        {
          "tone": 2,
          "pinyin_tone": "bíng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "bǐng",
          "char": "饼"
        },
        {
          "tone": 4,
          "pinyin_tone": "bìng",
          "char": "病"
        },
        {
          "tone": 5,
          "pinyin_tone": "bing",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "ing"
        ],
        "auxiliary_chars": [
          "玻",
          "英"
        ],
        "blend_method": "玻英 → bing"
      }
    },
    {
      "pinyin": "bu",
      "initial": "b",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "bū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "bú",
          "char": "不"
        },
        {
          "tone": 3,
          "pinyin_tone": "bǔ",
          "char": "补"
        },
        {
          "tone": 4,
          "pinyin_tone": "bù",
          "char": "步"
        },
        {
          "tone": 5,
          "pinyin_tone": "bu",
          "char": "不"
        }
      ],
      "decomposition": {
        "parts": [
          "b",
          "u"
        ],
        "auxiliary_chars": [
          "玻",
          "乌"
        ],
        "blend_method": "玻乌 → bu"
      }
    },
    {
      "pinyin": "pa",
      "initial": "p",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pā",
          "char": "趴"
        },
        {
          "tone": 2,
          "pinyin_tone": "pá",
          "char": "爬"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pà",
          "char": "怕"
        },
        {
          "tone": 5,
          "pinyin_tone": "pa",
          "char": "啪"
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "a"
        ],
        "auxiliary_chars": [
          "坡",
          "啊"
        ],
        "blend_method": "坡啊 → pa"
      }
    },
    {
      "pinyin": "po",
      "initial": "p",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pō",
          "char": "坡"
        },
        {
          "tone": 2,
          "pinyin_tone": "pó",
          "char": "婆"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pò",
          "char": "破"
        },
        {
          "tone": 5,
          "pinyin_tone": "po",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "o"
        ],
        "auxiliary_chars": [
          "坡",
          "喔"
        ],
        "blend_method": "坡喔 → po"
      }
    },
    {
      "pinyin": "pai",
      "initial": "p",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pāi",
          "char": "拍"
        },
        {
          "tone": 2,
          "pinyin_tone": "pái",
          "char": "排"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pài",
          "char": "派"
        },
        {
          "tone": 5,
          "pinyin_tone": "pai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ai"
        ],
        "auxiliary_chars": [
          "坡",
          "哀"
        ],
        "blend_method": "坡哀 → pai"
      }
    },
    {
      "pinyin": "pei",
      "initial": "p",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pēi",
          "char": "胚"
        },
        {
          "tone": 2,
          "pinyin_tone": "péi",
          "char": "陪"
        },
        {
          "tone": 3,
          "pinyin_tone": "pěi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pèi",
          "char": "配"
        },
        {
          "tone": 5,
          "pinyin_tone": "pei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ei"
        ],
        "auxiliary_chars": [
          "坡",
          "诶"
        ],
        "blend_method": "坡诶 → pei"
      }
    },
    {
      "pinyin": "pao",
      "initial": "p",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pāo",
          "char": "抛"
        },
        {
          "tone": 2,
          "pinyin_tone": "páo",
          "char": "袍"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǎo",
          "char": "跑"
        },
        {
          "tone": 4,
          "pinyin_tone": "pào",
          "char": "炮"
        },
        {
          "tone": 5,
          "pinyin_tone": "pao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ao"
        ],
        "auxiliary_chars": [
          "坡",
          "熬"
        ],
        "blend_method": "坡熬 → pao"
      }
    },
    {
      "pinyin": "pou",
      "initial": "p",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pōu",
          "char": "剖"
        },
        {
          "tone": 2,
          "pinyin_tone": "póu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "pǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pòu",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "pou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ou"
        ],
        "auxiliary_chars": [
          "坡",
          "欧"
        ],
        "blend_method": "坡欧 → pou"
      }
    },
    {
      "pinyin": "pan",
      "initial": "p",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pān",
          "char": "攀"
        },
        {
          "tone": 2,
          "pinyin_tone": "pán",
          "char": "盘"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pàn",
          "char": "判"
        },
        {
          "tone": 5,
          "pinyin_tone": "pan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "an"
        ],
        "auxiliary_chars": [
          "坡",
          "安"
        ],
        "blend_method": "坡安 → pan"
      }
    },
    {
      "pinyin": "pen",
      "initial": "p",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pēn",
          "char": "喷"
        },
        {
          "tone": 2,
          "pinyin_tone": "pén",
          "char": "盆"
        },
        {
          "tone": 3,
          "pinyin_tone": "pěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pèn",
          "char": "喷"
        },
        {
          "tone": 5,
          "pinyin_tone": "pen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "en"
        ],
        "auxiliary_chars": [
          "坡",
          "恩"
        ],
        "blend_method": "坡恩 → pen"
      }
    },
    {
      "pinyin": "pang",
      "initial": "p",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pāng",
          "char": "乓"
        },
        {
          "tone": 2,
          "pinyin_tone": "páng",
          "char": "旁"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pàng",
          "char": "胖"
        },
        {
          "tone": 5,
          "pinyin_tone": "pang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ang"
        ],
        "auxiliary_chars": [
          "坡",
          "昂"
        ],
        "blend_method": "坡昂 → pang"
      }
    },
    {
      "pinyin": "peng",
      "initial": "p",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pēng",
          "char": "烹"
        },
        {
          "tone": 2,
          "pinyin_tone": "péng",
          "char": "朋"
        },
        {
          "tone": 3,
          "pinyin_tone": "pěng",
          "char": "捧"
        },
        {
          "tone": 4,
          "pinyin_tone": "pèng",
          "char": "碰"
        },
        {
          "tone": 5,
          "pinyin_tone": "peng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "eng"
        ],
        "auxiliary_chars": [
          "坡",
          "鞥"
        ],
        "blend_method": "坡鞥 → peng"
      }
    },
    {
      "pinyin": "pi",
      "initial": "p",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pī",
          "char": "批"
        },
        {
          "tone": 2,
          "pinyin_tone": "pí",
          "char": "皮"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǐ",
          "char": "匹"
        },
        {
          "tone": 4,
          "pinyin_tone": "pì",
          "char": "屁"
        },
        {
          "tone": 5,
          "pinyin_tone": "pi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "i"
        ],
        "auxiliary_chars": [
          "坡",
          "衣"
        ],
        "blend_method": "坡衣 → pi"
      }
    },
    {
      "pinyin": "pie",
      "initial": "p",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "piē",
          "char": "撇"
        },
        {
          "tone": 2,
          "pinyin_tone": "pié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "piě",
          "char": "撇"
        },
        {
          "tone": 4,
          "pinyin_tone": "piè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "pie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "坡",
          "衣",
          "鹅"
        ],
        "blend_method": "坡衣鹅 → pie"
      }
    },
    {
      "pinyin": "piao",
      "initial": "p",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "piāo",
          "char": "飘"
        },
        {
          "tone": 2,
          "pinyin_tone": "piáo",
          "char": "瓢"
        },
        {
          "tone": 3,
          "pinyin_tone": "piǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "piào",
          "char": "票"
        },
        {
          "tone": 5,
          "pinyin_tone": "piao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "坡",
          "衣",
          "熬"
        ],
        "blend_method": "坡衣熬 → piao"
      }
    },
    {
      "pinyin": "pian",
      "initial": "p",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "piān",
          "char": "偏"
        },
        {
          "tone": 2,
          "pinyin_tone": "pián",
          "char": "便"
        },
        {
          "tone": 3,
          "pinyin_tone": "piǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "piàn",
          "char": "片"
        },
        {
          "tone": 5,
          "pinyin_tone": "pian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "坡",
          "衣",
          "安"
        ],
        "blend_method": "坡衣安 → pian"
      }
    },
    {
      "pinyin": "pin",
      "initial": "p",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pīn",
          "char": "拼"
        },
        {
          "tone": 2,
          "pinyin_tone": "pín",
          "char": "贫"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǐn",
          "char": "品"
        },
        {
          "tone": 4,
          "pinyin_tone": "pìn",
          "char": "聘"
        },
        {
          "tone": 5,
          "pinyin_tone": "pin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "in"
        ],
        "auxiliary_chars": [
          "坡",
          "因"
        ],
        "blend_method": "坡因 → pin"
      }
    },
    {
      "pinyin": "ping",
      "initial": "p",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pīng",
          "char": "乒"
        },
        {
          "tone": 2,
          "pinyin_tone": "píng",
          "char": "平"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǐng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "pìng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ping",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "ing"
        ],
        "auxiliary_chars": [
          "坡",
          "英"
        ],
        "blend_method": "坡英 → ping"
      }
    },
    {
      "pinyin": "pu",
      "initial": "p",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "pū",
          "char": "扑"
        },
        {
          "tone": 2,
          "pinyin_tone": "pú",
          "char": "仆"
        },
        {
          "tone": 3,
          "pinyin_tone": "pǔ",
          "char": "普"
        },
        {
          "tone": 4,
          "pinyin_tone": "pù",
          "char": "铺"
        },
        {
          "tone": 5,
          "pinyin_tone": "pu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "p",
          "u"
        ],
        "auxiliary_chars": [
          "坡",
          "乌"
        ],
        "blend_method": "坡乌 → pu"
      }
    },
    {
      "pinyin": "ma",
      "initial": "m",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mā",
          "char": "妈"
        },
        {
          "tone": 2,
          "pinyin_tone": "má",
          "char": "麻"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǎ",
          "char": "马"
        },
        {
          "tone": 4,
          "pinyin_tone": "mà",
          "char": "骂"
        },
        {
          "tone": 5,
          "pinyin_tone": "ma",
          "char": "吗"
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "a"
        ],
        "auxiliary_chars": [
          "摸",
          "啊"
        ],
        "blend_method": "摸啊 → ma"
      }
    },
    {
      "pinyin": "mo",
      "initial": "m",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mō",
          "char": "摸"
        },
        {
          "tone": 2,
          "pinyin_tone": "mó",
          "char": "模"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǒ",
          "char": "抹"
        },
        {
          "tone": 4,
          "pinyin_tone": "mò",
          "char": "末"
        },
        {
          "tone": 5,
          "pinyin_tone": "mo",
          "char": "么"
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "o"
        ],
        "auxiliary_chars": [
          "摸",
          "喔"
        ],
        "blend_method": "摸喔 → mo"
      }
    },
    {
      "pinyin": "me",
      "initial": "m",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "mé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "mě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "mè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "me",
          "char": "么"
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "e"
        ],
        "auxiliary_chars": [
          "摸",
          "鹅"
        ],
        "blend_method": "摸鹅 → me"
      }
    },
    {
      "pinyin": "mai",
      "initial": "m",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "māi",
          "char": "埋"
        },
        {
          "tone": 2,
          "pinyin_tone": "mái",
          "char": "埋"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǎi",
          "char": "买"
        },
        {
          "tone": 4,
          "pinyin_tone": "mài",
          "char": "卖"
        },
        {
          "tone": 5,
          "pinyin_tone": "mai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ai"
        ],
        "auxiliary_chars": [
          "摸",
          "哀"
        ],
        "blend_method": "摸哀 → mai"
      }
    },
    {
      "pinyin": "mei",
      "initial": "m",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "méi",
          "char": "没"
        },
        {
          "tone": 3,
          "pinyin_tone": "měi",
          "char": "美"
        },
        {
          "tone": 4,
          "pinyin_tone": "mèi",
          "char": "妹"
        },
        {
          "tone": 5,
          "pinyin_tone": "mei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ei"
        ],
        "auxiliary_chars": [
          "摸",
          "诶"
        ],
        "blend_method": "摸诶 → mei"
      }
    },
    {
      "pinyin": "mao",
      "initial": "m",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "māo",
          "char": "猫"
        },
        {
          "tone": 2,
          "pinyin_tone": "máo",
          "char": "毛"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǎo",
          "char": "卯"
        },
        {
          "tone": 4,
          "pinyin_tone": "mào",
          "char": "帽"
        },
        {
          "tone": 5,
          "pinyin_tone": "mao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ao"
        ],
        "auxiliary_chars": [
          "摸",
          "熬"
        ],
        "blend_method": "摸熬 → mao"
      }
    },
    {
      "pinyin": "mou",
      "initial": "m",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mōu",
          "char": "哞"
        },
        {
          "tone": 2,
          "pinyin_tone": "móu",
          "char": "谋"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǒu",
          "char": "某"
        },
        {
          "tone": 4,
          "pinyin_tone": "mòu",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "mou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ou"
        ],
        "auxiliary_chars": [
          "摸",
          "欧"
        ],
        "blend_method": "摸欧 → mou"
      }
    },
    {
      "pinyin": "man",
      "initial": "m",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "mán",
          "char": "瞒"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǎn",
          "char": "满"
        },
        {
          "tone": 4,
          "pinyin_tone": "màn",
          "char": "慢"
        },
        {
          "tone": 5,
          "pinyin_tone": "man",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "an"
        ],
        "auxiliary_chars": [
          "摸",
          "安"
        ],
        "blend_method": "摸安 → man"
      }
    },
    {
      "pinyin": "men",
      "initial": "m",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mēn",
          "char": "闷"
        },
        {
          "tone": 2,
          "pinyin_tone": "mén",
          "char": "门"
        },
        {
          "tone": 3,
          "pinyin_tone": "měn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "mèn",
          "char": "闷"
        },
        {
          "tone": 5,
          "pinyin_tone": "men",
          "char": "们"
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "en"
        ],
        "auxiliary_chars": [
          "摸",
          "恩"
        ],
        "blend_method": "摸恩 → men"
      }
    },
    {
      "pinyin": "mang",
      "initial": "m",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "māng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "máng",
          "char": "忙"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǎng",
          "char": "莽"
        },
        {
          "tone": 4,
          "pinyin_tone": "màng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "mang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ang"
        ],
        "auxiliary_chars": [
          "摸",
          "昂"
        ],
        "blend_method": "摸昂 → mang"
      }
    },
    {
      "pinyin": "meng",
      "initial": "m",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mēng",
          "char": "蒙"
        },
        {
          "tone": 2,
          "pinyin_tone": "méng",
          "char": "蒙"
        },
        {
          "tone": 3,
          "pinyin_tone": "měng",
          "char": "猛"
        },
        {
          "tone": 4,
          "pinyin_tone": "mèng",
          "char": "梦"
        },
        {
          "tone": 5,
          "pinyin_tone": "meng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "eng"
        ],
        "auxiliary_chars": [
          "摸",
          "鞥"
        ],
        "blend_method": "摸鞥 → meng"
      }
    },
    {
      "pinyin": "mi",
      "initial": "m",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mī",
          "char": "咪"
        },
        {
          "tone": 2,
          "pinyin_tone": "mí",
          "char": "迷"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǐ",
          "char": "米"
        },
        {
          "tone": 4,
          "pinyin_tone": "mì",
          "char": "密"
        },
        {
          "tone": 5,
          "pinyin_tone": "mi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "i"
        ],
        "auxiliary_chars": [
          "摸",
          "衣"
        ],
        "blend_method": "摸衣 → mi"
      }
    },
    {
      "pinyin": "mie",
      "initial": "m",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "miē",
          "char": "咩"
        },
        {
          "tone": 2,
          "pinyin_tone": "mié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "miě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "miè",
          "char": "灭"
        },
        {
          "tone": 5,
          "pinyin_tone": "mie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "摸",
          "衣",
          "鹅"
        ],
        "blend_method": "摸衣鹅 → mie"
      }
    },
    {
      "pinyin": "miao",
      "initial": "m",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "miāo",
          "char": "喵"
        },
        {
          "tone": 2,
          "pinyin_tone": "miáo",
          "char": "苗"
        },
        {
          "tone": 3,
          "pinyin_tone": "miǎo",
          "char": "秒"
        },
        {
          "tone": 4,
          "pinyin_tone": "miào",
          "char": "妙"
        },
        {
          "tone": 5,
          "pinyin_tone": "miao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "摸",
          "衣",
          "熬"
        ],
        "blend_method": "摸衣熬 → miao"
      }
    },
    {
      "pinyin": "miu",
      "initial": "m",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "miū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "miú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "miǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "miù",
          "char": "谬"
        },
        {
          "tone": 5,
          "pinyin_tone": "miu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "i",
          "u"
        ],
        "auxiliary_chars": [
          "摸",
          "衣",
          "乌"
        ],
        "blend_method": "摸衣乌 → miu"
      }
    },
    {
      "pinyin": "mian",
      "initial": "m",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "miān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "mián",
          "char": "棉"
        },
        {
          "tone": 3,
          "pinyin_tone": "miǎn",
          "char": "免"
        },
        {
          "tone": 4,
          "pinyin_tone": "miàn",
          "char": "面"
        },
        {
          "tone": 5,
          "pinyin_tone": "mian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "摸",
          "衣",
          "安"
        ],
        "blend_method": "摸衣安 → mian"
      }
    },
    {
      "pinyin": "min",
      "initial": "m",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mīn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "mín",
          "char": "民"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǐn",
          "char": "敏"
        },
        {
          "tone": 4,
          "pinyin_tone": "mìn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "min",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "in"
        ],
        "auxiliary_chars": [
          "摸",
          "因"
        ],
        "blend_method": "摸因 → min"
      }
    },
    {
      "pinyin": "ming",
      "initial": "m",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mīng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "míng",
          "char": "明"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǐng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "mìng",
          "char": "命"
        },
        {
          "tone": 5,
          "pinyin_tone": "ming",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "ing"
        ],
        "auxiliary_chars": [
          "摸",
          "英"
        ],
        "blend_method": "摸英 → ming"
      }
    },
    {
      "pinyin": "mu",
      "initial": "m",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "mū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "mú",
          "char": "模"
        },
        {
          "tone": 3,
          "pinyin_tone": "mǔ",
          "char": "母"
        },
        {
          "tone": 4,
          "pinyin_tone": "mù",
          "char": "木"
        },
        {
          "tone": 5,
          "pinyin_tone": "mu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "m",
          "u"
        ],
        "auxiliary_chars": [
          "摸",
          "乌"
        ],
        "blend_method": "摸乌 → mu"
      }
    },
    {
      "pinyin": "fa",
      "initial": "f",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fā",
          "char": "发"
        },
        {
          "tone": 2,
          "pinyin_tone": "fá",
          "char": "罚"
        },
        {
          "tone": 3,
          "pinyin_tone": "fǎ",
          "char": "法"
        },
        {
          "tone": 4,
          "pinyin_tone": "fà",
          "char": "发"
        },
        {
          "tone": 5,
          "pinyin_tone": "fa",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "a"
        ],
        "auxiliary_chars": [
          "佛",
          "啊"
        ],
        "blend_method": "佛啊 → fa"
      }
    },
    {
      "pinyin": "fo",
      "initial": "f",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "fó",
          "char": "佛"
        },
        {
          "tone": 3,
          "pinyin_tone": "fǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "fò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "fo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "o"
        ],
        "auxiliary_chars": [
          "佛",
          "喔"
        ],
        "blend_method": "佛喔 → fo"
      }
    },
    {
      "pinyin": "fei",
      "initial": "f",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fēi",
          "char": "飞"
        },
        {
          "tone": 2,
          "pinyin_tone": "féi",
          "char": "肥"
        },
        {
          "tone": 3,
          "pinyin_tone": "fěi",
          "char": "匪"
        },
        {
          "tone": 4,
          "pinyin_tone": "fèi",
          "char": "费"
        },
        {
          "tone": 5,
          "pinyin_tone": "fei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "ei"
        ],
        "auxiliary_chars": [
          "佛",
          "诶"
        ],
        "blend_method": "佛诶 → fei"
      }
    },
    {
      "pinyin": "fou",
      "initial": "f",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "fóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "fǒu",
          "char": "否"
        },
        {
          "tone": 4,
          "pinyin_tone": "fòu",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "fou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "ou"
        ],
        "auxiliary_chars": [
          "佛",
          "欧"
        ],
        "blend_method": "佛欧 → fou"
      }
    },
    {
      "pinyin": "fan",
      "initial": "f",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fān",
          "char": "翻"
        },
        {
          "tone": 2,
          "pinyin_tone": "fán",
          "char": "烦"
        },
        {
          "tone": 3,
          "pinyin_tone": "fǎn",
          "char": "反"
        },
        {
          "tone": 4,
          "pinyin_tone": "fàn",
          "char": "饭"
        },
        {
          "tone": 5,
          "pinyin_tone": "fan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "an"
        ],
        "auxiliary_chars": [
          "佛",
          "安"
        ],
        "blend_method": "佛安 → fan"
      }
    },
    {
      "pinyin": "fen",
      "initial": "f",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fēn",
          "char": "分"
        },
        {
          "tone": 2,
          "pinyin_tone": "fén",
          "char": "坟"
        },
        {
          "tone": 3,
          "pinyin_tone": "fěn",
          "char": "粉"
        },
        {
          "tone": 4,
          "pinyin_tone": "fèn",
          "char": "份"
        },
        {
          "tone": 5,
          "pinyin_tone": "fen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "en"
        ],
        "auxiliary_chars": [
          "佛",
          "恩"
        ],
        "blend_method": "佛恩 → fen"
      }
    },
    {
      "pinyin": "fang",
      "initial": "f",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fāng",
          "char": "方"
        },
        {
          "tone": 2,
          "pinyin_tone": "fáng",
          "char": "房"
        },
        {
          "tone": 3,
          "pinyin_tone": "fǎng",
          "char": "仿"
        },
        {
          "tone": 4,
          "pinyin_tone": "fàng",
          "char": "放"
        },
        {
          "tone": 5,
          "pinyin_tone": "fang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "ang"
        ],
        "auxiliary_chars": [
          "佛",
          "昂"
        ],
        "blend_method": "佛昂 → fang"
      }
    },
    {
      "pinyin": "feng",
      "initial": "f",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fēng",
          "char": "风"
        },
        {
          "tone": 2,
          "pinyin_tone": "féng",
          "char": "逢"
        },
        {
          "tone": 3,
          "pinyin_tone": "fěng",
          "char": "讽"
        },
        {
          "tone": 4,
          "pinyin_tone": "fèng",
          "char": "凤"
        },
        {
          "tone": 5,
          "pinyin_tone": "feng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "eng"
        ],
        "auxiliary_chars": [
          "佛",
          "鞥"
        ],
        "blend_method": "佛鞥 → feng"
      }
    },
    {
      "pinyin": "fu",
      "initial": "f",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "fū",
          "char": "夫"
        },
        {
          "tone": 2,
          "pinyin_tone": "fú",
          "char": "福"
        },
        {
          "tone": 3,
          "pinyin_tone": "fǔ",
          "char": "府"
        },
        {
          "tone": 4,
          "pinyin_tone": "fù",
          "char": "父"
        },
        {
          "tone": 5,
          "pinyin_tone": "fu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "f",
          "u"
        ],
        "auxiliary_chars": [
          "佛",
          "乌"
        ],
        "blend_method": "佛乌 → fu"
      }
    },
    {
      "pinyin": "da",
      "initial": "d",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dā",
          "char": "搭"
        },
        {
          "tone": 2,
          "pinyin_tone": "dá",
          "char": "达"
        },
        {
          "tone": 3,
          "pinyin_tone": "dǎ",
          "char": "打"
        },
        {
          "tone": 4,
          "pinyin_tone": "dà",
          "char": "大"
        },
        {
          "tone": 5,
          "pinyin_tone": "da",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "a"
        ],
        "auxiliary_chars": [
          "德",
          "啊"
        ],
        "blend_method": "德啊 → da"
      }
    },
    {
      "pinyin": "de",
      "initial": "d",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dē",
          "char": "德"
        },
        {
          "tone": 2,
          "pinyin_tone": "dé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "dè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "de",
          "char": "的"
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "e"
        ],
        "auxiliary_chars": [
          "德",
          "鹅"
        ],
        "blend_method": "德鹅 → de"
      }
    },
    {
      "pinyin": "dai",
      "initial": "d",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dāi",
          "char": "呆"
        },
        {
          "tone": 2,
          "pinyin_tone": "dái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "dài",
          "char": "代"
        },
        {
          "tone": 5,
          "pinyin_tone": "dai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ai"
        ],
        "auxiliary_chars": [
          "德",
          "哀"
        ],
        "blend_method": "德哀 → dai"
      }
    },
    {
      "pinyin": "dei",
      "initial": "d",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "déi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "děi",
          "char": "得"
        },
        {
          "tone": 4,
          "pinyin_tone": "dèi",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "dei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ei"
        ],
        "auxiliary_chars": [
          "德",
          "诶"
        ],
        "blend_method": "德诶 → dei"
      }
    },
    {
      "pinyin": "den",
      "initial": "d",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "dén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "děn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "dèn",
          "char": "扽"
        },
        {
          "tone": 5,
          "pinyin_tone": "den",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "en"
        ],
        "auxiliary_chars": [
          "德",
          "恩"
        ],
        "blend_method": "德恩 → den"
      }
    },
    {
      "pinyin": "dao",
      "initial": "d",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dāo",
          "char": "刀"
        },
        {
          "tone": 2,
          "pinyin_tone": "dáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǎo",
          "char": "岛"
        },
        {
          "tone": 4,
          "pinyin_tone": "dào",
          "char": "到"
        },
        {
          "tone": 5,
          "pinyin_tone": "dao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ao"
        ],
        "auxiliary_chars": [
          "德",
          "熬"
        ],
        "blend_method": "德熬 → dao"
      }
    },
    {
      "pinyin": "dou",
      "initial": "d",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dōu",
          "char": "兜"
        },
        {
          "tone": 2,
          "pinyin_tone": "dóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǒu",
          "char": "斗"
        },
        {
          "tone": 4,
          "pinyin_tone": "dòu",
          "char": "豆"
        },
        {
          "tone": 5,
          "pinyin_tone": "dou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ou"
        ],
        "auxiliary_chars": [
          "德",
          "欧"
        ],
        "blend_method": "德欧 → dou"
      }
    },
    {
      "pinyin": "dan",
      "initial": "d",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dān",
          "char": "单"
        },
        {
          "tone": 2,
          "pinyin_tone": "dán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǎn",
          "char": "胆"
        },
        {
          "tone": 4,
          "pinyin_tone": "dàn",
          "char": "但"
        },
        {
          "tone": 5,
          "pinyin_tone": "dan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "an"
        ],
        "auxiliary_chars": [
          "德",
          "安"
        ],
        "blend_method": "德安 → dan"
      }
    },
    {
      "pinyin": "dang",
      "initial": "d",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dāng",
          "char": "当"
        },
        {
          "tone": 2,
          "pinyin_tone": "dáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǎng",
          "char": "挡"
        },
        {
          "tone": 4,
          "pinyin_tone": "dàng",
          "char": "当"
        },
        {
          "tone": 5,
          "pinyin_tone": "dang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ang"
        ],
        "auxiliary_chars": [
          "德",
          "昂"
        ],
        "blend_method": "德昂 → dang"
      }
    },
    {
      "pinyin": "deng",
      "initial": "d",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dēng",
          "char": "灯"
        },
        {
          "tone": 2,
          "pinyin_tone": "déng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "děng",
          "char": "等"
        },
        {
          "tone": 4,
          "pinyin_tone": "dèng",
          "char": "邓"
        },
        {
          "tone": 5,
          "pinyin_tone": "deng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "eng"
        ],
        "auxiliary_chars": [
          "德",
          "鞥"
        ],
        "blend_method": "德鞥 → deng"
      }
    },
    {
      "pinyin": "dong",
      "initial": "d",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dōng",
          "char": "东"
        },
        {
          "tone": 2,
          "pinyin_tone": "dóng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǒng",
          "char": "懂"
        },
        {
          "tone": 4,
          "pinyin_tone": "dòng",
          "char": "动"
        },
        {
          "tone": 5,
          "pinyin_tone": "dong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ong"
        ],
        "auxiliary_chars": [
          "德",
          "翁"
        ],
        "blend_method": "德翁 → dong"
      }
    },
    {
      "pinyin": "di",
      "initial": "d",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dī",
          "char": "低"
        },
        {
          "tone": 2,
          "pinyin_tone": "dí",
          "char": "敌"
        },
        {
          "tone": 3,
          "pinyin_tone": "dǐ",
          "char": "底"
        },
        {
          "tone": 4,
          "pinyin_tone": "dì",
          "char": "地"
        },
        {
          "tone": 5,
          "pinyin_tone": "di",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i"
        ],
        "auxiliary_chars": [
          "德",
          "衣"
        ],
        "blend_method": "德衣 → di"
      }
    },
    {
      "pinyin": "dia",
      "initial": "d",
      "final": "ia",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "diā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "diá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "diǎ",
          "char": "嗲"
        },
        {
          "tone": 4,
          "pinyin_tone": "dià",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "dia",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i",
          "a"
        ],
        "auxiliary_chars": [
          "德",
          "衣",
          "啊"
        ],
        "blend_method": "德衣啊 → dia"
      }
    },
    {
      "pinyin": "die",
      "initial": "d",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "diē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "dié",
          "char": "碟"
        },
        {
          "tone": 3,
          "pinyin_tone": "diě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "diè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "die",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "德",
          "衣",
          "鹅"
        ],
        "blend_method": "德衣鹅 → die"
      }
    },
    {
      "pinyin": "diao",
      "initial": "d",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "diāo",
          "char": "雕"
        },
        {
          "tone": 2,
          "pinyin_tone": "diáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "diǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "diào",
          "char": "掉"
        },
        {
          "tone": 5,
          "pinyin_tone": "diao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "德",
          "衣",
          "熬"
        ],
        "blend_method": "德衣熬 → diao"
      }
    },
    {
      "pinyin": "diu",
      "initial": "d",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "diū",
          "char": "丢"
        },
        {
          "tone": 2,
          "pinyin_tone": "diú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "diǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "diù",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "diu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i",
          "u"
        ],
        "auxiliary_chars": [
          "德",
          "衣",
          "乌"
        ],
        "blend_method": "德衣乌 → diu"
      }
    },
    {
      "pinyin": "dian",
      "initial": "d",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "diān",
          "char": "颠"
        },
        {
          "tone": 2,
          "pinyin_tone": "dián",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "diǎn",
          "char": "典"
        },
        {
          "tone": 4,
          "pinyin_tone": "diàn",
          "char": "电"
        },
        {
          "tone": 5,
          "pinyin_tone": "dian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "德",
          "衣",
          "安"
        ],
        "blend_method": "德衣安 → dian"
      }
    },
    {
      "pinyin": "ding",
      "initial": "d",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dīng",
          "char": "丁"
        },
        {
          "tone": 2,
          "pinyin_tone": "díng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǐng",
          "char": "顶"
        },
        {
          "tone": 4,
          "pinyin_tone": "dìng",
          "char": "定"
        },
        {
          "tone": 5,
          "pinyin_tone": "ding",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "ing"
        ],
        "auxiliary_chars": [
          "德",
          "英"
        ],
        "blend_method": "德英 → ding"
      }
    },
    {
      "pinyin": "du",
      "initial": "d",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dū",
          "char": "都"
        },
        {
          "tone": 2,
          "pinyin_tone": "dú",
          "char": "独"
        },
        {
          "tone": 3,
          "pinyin_tone": "dǔ",
          "char": "堵"
        },
        {
          "tone": 4,
          "pinyin_tone": "dù",
          "char": "度"
        },
        {
          "tone": 5,
          "pinyin_tone": "du",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "u"
        ],
        "auxiliary_chars": [
          "德",
          "乌"
        ],
        "blend_method": "德乌 → du"
      }
    },
    {
      "pinyin": "duo",
      "initial": "d",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "duō",
          "char": "多"
        },
        {
          "tone": 2,
          "pinyin_tone": "duó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "duǒ",
          "char": "朵"
        },
        {
          "tone": 4,
          "pinyin_tone": "duò",
          "char": "夺"
        },
        {
          "tone": 5,
          "pinyin_tone": "duo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "德",
          "乌",
          "喔"
        ],
        "blend_method": "德乌喔 → duo"
      }
    },
    {
      "pinyin": "dui",
      "initial": "d",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "duī",
          "char": "堆"
        },
        {
          "tone": 2,
          "pinyin_tone": "duí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "duǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "duì",
          "char": "对"
        },
        {
          "tone": 5,
          "pinyin_tone": "dui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "德",
          "乌",
          "衣"
        ],
        "blend_method": "德乌衣 → dui"
      }
    },
    {
      "pinyin": "duan",
      "initial": "d",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "duān",
          "char": "端"
        },
        {
          "tone": 2,
          "pinyin_tone": "duán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "duǎn",
          "char": "短"
        },
        {
          "tone": 4,
          "pinyin_tone": "duàn",
          "char": "断"
        },
        {
          "tone": 5,
          "pinyin_tone": "duan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "德",
          "乌",
          "安"
        ],
        "blend_method": "德乌安 → duan"
      }
    },
    {
      "pinyin": "dun",
      "initial": "d",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "dūn",
          "char": "蹲"
        },
        {
          "tone": 2,
          "pinyin_tone": "dún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "dǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "dùn",
          "char": "顿"
        },
        {
          "tone": 5,
          "pinyin_tone": "dun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "d",
          "un"
        ],
        "auxiliary_chars": [
          "德",
          "温"
        ],
        "blend_method": "德温 → dun"
      }
    },
    {
      "pinyin": "ta",
      "initial": "t",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tā",
          "char": "他"
        },
        {
          "tone": 2,
          "pinyin_tone": "tá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "tǎ",
          "char": "塔"
        },
        {
          "tone": 4,
          "pinyin_tone": "tà",
          "char": "踏"
        },
        {
          "tone": 5,
          "pinyin_tone": "ta",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "a"
        ],
        "auxiliary_chars": [
          "特",
          "啊"
        ],
        "blend_method": "特啊 → ta"
      }
    },
    {
      "pinyin": "te",
      "initial": "t",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "té",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "tě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tè",
          "char": "特"
        },
        {
          "tone": 5,
          "pinyin_tone": "te",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "e"
        ],
        "auxiliary_chars": [
          "特",
          "鹅"
        ],
        "blend_method": "特鹅 → te"
      }
    },
    {
      "pinyin": "tai",
      "initial": "t",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tāi",
          "char": "台"
        },
        {
          "tone": 2,
          "pinyin_tone": "tái",
          "char": "台"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tài",
          "char": "太"
        },
        {
          "tone": 5,
          "pinyin_tone": "tai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ai"
        ],
        "auxiliary_chars": [
          "特",
          "哀"
        ],
        "blend_method": "特哀 → tai"
      }
    },
    {
      "pinyin": "tao",
      "initial": "t",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tāo",
          "char": "涛"
        },
        {
          "tone": 2,
          "pinyin_tone": "táo",
          "char": "桃"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tào",
          "char": "套"
        },
        {
          "tone": 5,
          "pinyin_tone": "tao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ao"
        ],
        "auxiliary_chars": [
          "特",
          "熬"
        ],
        "blend_method": "特熬 → tao"
      }
    },
    {
      "pinyin": "tou",
      "initial": "t",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tōu",
          "char": "偷"
        },
        {
          "tone": 2,
          "pinyin_tone": "tóu",
          "char": "头"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tòu",
          "char": "透"
        },
        {
          "tone": 5,
          "pinyin_tone": "tou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ou"
        ],
        "auxiliary_chars": [
          "特",
          "欧"
        ],
        "blend_method": "特欧 → tou"
      }
    },
    {
      "pinyin": "tan",
      "initial": "t",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tān",
          "char": "摊"
        },
        {
          "tone": 2,
          "pinyin_tone": "tán",
          "char": "谈"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǎn",
          "char": "坦"
        },
        {
          "tone": 4,
          "pinyin_tone": "tàn",
          "char": "叹"
        },
        {
          "tone": 5,
          "pinyin_tone": "tan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "an"
        ],
        "auxiliary_chars": [
          "特",
          "安"
        ],
        "blend_method": "特安 → tan"
      }
    },
    {
      "pinyin": "tang",
      "initial": "t",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tāng",
          "char": "汤"
        },
        {
          "tone": 2,
          "pinyin_tone": "táng",
          "char": "唐"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǎng",
          "char": "躺"
        },
        {
          "tone": 4,
          "pinyin_tone": "tàng",
          "char": "烫"
        },
        {
          "tone": 5,
          "pinyin_tone": "tang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ang"
        ],
        "auxiliary_chars": [
          "特",
          "昂"
        ],
        "blend_method": "特昂 → tang"
      }
    },
    {
      "pinyin": "teng",
      "initial": "t",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "téng",
          "char": "腾"
        },
        {
          "tone": 3,
          "pinyin_tone": "těng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "teng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "eng"
        ],
        "auxiliary_chars": [
          "特",
          "鞥"
        ],
        "blend_method": "特鞥 → teng"
      }
    },
    {
      "pinyin": "tong",
      "initial": "t",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tōng",
          "char": "通"
        },
        {
          "tone": 2,
          "pinyin_tone": "tóng",
          "char": "同"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǒng",
          "char": "桶"
        },
        {
          "tone": 4,
          "pinyin_tone": "tòng",
          "char": "痛"
        },
        {
          "tone": 5,
          "pinyin_tone": "tong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ong"
        ],
        "auxiliary_chars": [
          "特",
          "翁"
        ],
        "blend_method": "特翁 → tong"
      }
    },
    {
      "pinyin": "ti",
      "initial": "t",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tī",
          "char": "踢"
        },
        {
          "tone": 2,
          "pinyin_tone": "tí",
          "char": "题"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǐ",
          "char": "体"
        },
        {
          "tone": 4,
          "pinyin_tone": "tì",
          "char": "替"
        },
        {
          "tone": 5,
          "pinyin_tone": "ti",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "i"
        ],
        "auxiliary_chars": [
          "特",
          "衣"
        ],
        "blend_method": "特衣 → ti"
      }
    },
    {
      "pinyin": "tie",
      "initial": "t",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tiē",
          "char": "贴"
        },
        {
          "tone": 2,
          "pinyin_tone": "tié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "tiě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tiè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "tie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "特",
          "衣",
          "鹅"
        ],
        "blend_method": "特衣鹅 → tie"
      }
    },
    {
      "pinyin": "tiao",
      "initial": "t",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tiāo",
          "char": "挑"
        },
        {
          "tone": 2,
          "pinyin_tone": "tiáo",
          "char": "条"
        },
        {
          "tone": 3,
          "pinyin_tone": "tiǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tiào",
          "char": "跳"
        },
        {
          "tone": 5,
          "pinyin_tone": "tiao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "特",
          "衣",
          "熬"
        ],
        "blend_method": "特衣熬 → tiao"
      }
    },
    {
      "pinyin": "tian",
      "initial": "t",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tiān",
          "char": "天"
        },
        {
          "tone": 2,
          "pinyin_tone": "tián",
          "char": "田"
        },
        {
          "tone": 3,
          "pinyin_tone": "tiǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tiàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "tian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "特",
          "衣",
          "安"
        ],
        "blend_method": "特衣安 → tian"
      }
    },
    {
      "pinyin": "ting",
      "initial": "t",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tīng",
          "char": "听"
        },
        {
          "tone": 2,
          "pinyin_tone": "tíng",
          "char": "庭"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǐng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tìng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ting",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "ing"
        ],
        "auxiliary_chars": [
          "特",
          "英"
        ],
        "blend_method": "特英 → ting"
      }
    },
    {
      "pinyin": "tu",
      "initial": "t",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tū",
          "char": "突"
        },
        {
          "tone": 2,
          "pinyin_tone": "tú",
          "char": "图"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǔ",
          "char": "土"
        },
        {
          "tone": 4,
          "pinyin_tone": "tù",
          "char": "兔"
        },
        {
          "tone": 5,
          "pinyin_tone": "tu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "u"
        ],
        "auxiliary_chars": [
          "特",
          "乌"
        ],
        "blend_method": "特乌 → tu"
      }
    },
    {
      "pinyin": "tuo",
      "initial": "t",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tuō",
          "char": "拖"
        },
        {
          "tone": 2,
          "pinyin_tone": "tuó",
          "char": "驼"
        },
        {
          "tone": 3,
          "pinyin_tone": "tuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tuò",
          "char": "脱"
        },
        {
          "tone": 5,
          "pinyin_tone": "tuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "特",
          "乌",
          "喔"
        ],
        "blend_method": "特乌喔 → tuo"
      }
    },
    {
      "pinyin": "tui",
      "initial": "t",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tuī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "tuí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "tuǐ",
          "char": "腿"
        },
        {
          "tone": 4,
          "pinyin_tone": "tuì",
          "char": "退"
        },
        {
          "tone": 5,
          "pinyin_tone": "tui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "特",
          "乌",
          "衣"
        ],
        "blend_method": "特乌衣 → tui"
      }
    },
    {
      "pinyin": "tuan",
      "initial": "t",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tuān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "tuán",
          "char": "团"
        },
        {
          "tone": 3,
          "pinyin_tone": "tuǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tuàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "tuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "特",
          "乌",
          "安"
        ],
        "blend_method": "特乌安 → tuan"
      }
    },
    {
      "pinyin": "tun",
      "initial": "t",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "tūn",
          "char": "吞"
        },
        {
          "tone": 2,
          "pinyin_tone": "tún",
          "char": "屯"
        },
        {
          "tone": 3,
          "pinyin_tone": "tǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "tùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "tun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "t",
          "un"
        ],
        "auxiliary_chars": [
          "特",
          "温"
        ],
        "blend_method": "特温 → tun"
      }
    },
    {
      "pinyin": "na",
      "initial": "n",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ná",
          "char": "拿"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǎ",
          "char": "哪"
        },
        {
          "tone": 4,
          "pinyin_tone": "nà",
          "char": "那"
        },
        {
          "tone": 5,
          "pinyin_tone": "na",
          "char": "呐"
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "a"
        ],
        "auxiliary_chars": [
          "讷",
          "啊"
        ],
        "blend_method": "讷啊 → na"
      }
    },
    {
      "pinyin": "ne",
      "initial": "n",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "né",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ně",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ne",
          "char": "呢"
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "e"
        ],
        "auxiliary_chars": [
          "讷",
          "鹅"
        ],
        "blend_method": "讷鹅 → ne"
      }
    },
    {
      "pinyin": "nai",
      "initial": "n",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nǎi",
          "char": "奶"
        },
        {
          "tone": 4,
          "pinyin_tone": "nài",
          "char": "耐"
        },
        {
          "tone": 5,
          "pinyin_tone": "nai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ai"
        ],
        "auxiliary_chars": [
          "讷",
          "哀"
        ],
        "blend_method": "讷哀 → nai"
      }
    },
    {
      "pinyin": "nei",
      "initial": "n",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "néi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "něi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nèi",
          "char": "内"
        },
        {
          "tone": 5,
          "pinyin_tone": "nei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ei"
        ],
        "auxiliary_chars": [
          "讷",
          "诶"
        ],
        "blend_method": "讷诶 → nei"
      }
    },
    {
      "pinyin": "nao",
      "initial": "n",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "náo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nǎo",
          "char": "脑"
        },
        {
          "tone": 4,
          "pinyin_tone": "nào",
          "char": "闹"
        },
        {
          "tone": 5,
          "pinyin_tone": "nao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ao"
        ],
        "auxiliary_chars": [
          "讷",
          "熬"
        ],
        "blend_method": "讷熬 → nao"
      }
    },
    {
      "pinyin": "nou",
      "initial": "n",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nòu",
          "char": "耨"
        },
        {
          "tone": 5,
          "pinyin_tone": "nou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ou"
        ],
        "auxiliary_chars": [
          "讷",
          "欧"
        ],
        "blend_method": "讷欧 → nou"
      }
    },
    {
      "pinyin": "nan",
      "initial": "n",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nán",
          "char": "南"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nàn",
          "char": "难"
        },
        {
          "tone": 5,
          "pinyin_tone": "nan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "an"
        ],
        "auxiliary_chars": [
          "讷",
          "安"
        ],
        "blend_method": "讷安 → nan"
      }
    },
    {
      "pinyin": "nen",
      "initial": "n",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "něn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nèn",
          "char": "嫩"
        },
        {
          "tone": 5,
          "pinyin_tone": "nen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "en"
        ],
        "auxiliary_chars": [
          "讷",
          "恩"
        ],
        "blend_method": "讷恩 → nen"
      }
    },
    {
      "pinyin": "nang",
      "initial": "n",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nāng",
          "char": "囊"
        },
        {
          "tone": 2,
          "pinyin_tone": "náng",
          "char": "囊"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "nang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ang"
        ],
        "auxiliary_chars": [
          "讷",
          "昂"
        ],
        "blend_method": "讷昂 → nang"
      }
    },
    {
      "pinyin": "neng",
      "initial": "n",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "néng",
          "char": "能"
        },
        {
          "tone": 3,
          "pinyin_tone": "něng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "neng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "eng"
        ],
        "auxiliary_chars": [
          "讷",
          "鞥"
        ],
        "blend_method": "讷鞥 → neng"
      }
    },
    {
      "pinyin": "nong",
      "initial": "n",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nōng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nóng",
          "char": "农"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nòng",
          "char": "弄"
        },
        {
          "tone": 5,
          "pinyin_tone": "nong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ong"
        ],
        "auxiliary_chars": [
          "讷",
          "翁"
        ],
        "blend_method": "讷翁 → nong"
      }
    },
    {
      "pinyin": "ni",
      "initial": "n",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nī",
          "char": "妮"
        },
        {
          "tone": 2,
          "pinyin_tone": "ní",
          "char": "泥"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǐ",
          "char": "你"
        },
        {
          "tone": 4,
          "pinyin_tone": "nì",
          "char": "逆"
        },
        {
          "tone": 5,
          "pinyin_tone": "ni",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i"
        ],
        "auxiliary_chars": [
          "讷",
          "衣"
        ],
        "blend_method": "讷衣 → ni"
      }
    },
    {
      "pinyin": "nie",
      "initial": "n",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "niē",
          "char": "捏"
        },
        {
          "tone": 2,
          "pinyin_tone": "nié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "niě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "niè",
          "char": "聂"
        },
        {
          "tone": 5,
          "pinyin_tone": "nie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "讷",
          "衣",
          "鹅"
        ],
        "blend_method": "讷衣鹅 → nie"
      }
    },
    {
      "pinyin": "niao",
      "initial": "n",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "niāo",
          "char": "鸟"
        },
        {
          "tone": 2,
          "pinyin_tone": "niáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "niǎo",
          "char": "鸟"
        },
        {
          "tone": 4,
          "pinyin_tone": "niào",
          "char": "尿"
        },
        {
          "tone": 5,
          "pinyin_tone": "niao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "讷",
          "衣",
          "熬"
        ],
        "blend_method": "讷衣熬 → niao"
      }
    },
    {
      "pinyin": "niu",
      "initial": "n",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "niū",
          "char": "妞"
        },
        {
          "tone": 2,
          "pinyin_tone": "niú",
          "char": "牛"
        },
        {
          "tone": 3,
          "pinyin_tone": "niǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "niù",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "niu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i",
          "u"
        ],
        "auxiliary_chars": [
          "讷",
          "衣",
          "乌"
        ],
        "blend_method": "讷衣乌 → niu"
      }
    },
    {
      "pinyin": "nian",
      "initial": "n",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "niān",
          "char": "蔫"
        },
        {
          "tone": 2,
          "pinyin_tone": "nián",
          "char": "年"
        },
        {
          "tone": 3,
          "pinyin_tone": "niǎn",
          "char": "碾"
        },
        {
          "tone": 4,
          "pinyin_tone": "niàn",
          "char": "念"
        },
        {
          "tone": 5,
          "pinyin_tone": "nian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "讷",
          "衣",
          "安"
        ],
        "blend_method": "讷衣安 → nian"
      }
    },
    {
      "pinyin": "nin",
      "initial": "n",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nīn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nín",
          "char": "您"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǐn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nìn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "nin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "in"
        ],
        "auxiliary_chars": [
          "讷",
          "因"
        ],
        "blend_method": "讷因 → nin"
      }
    },
    {
      "pinyin": "niang",
      "initial": "n",
      "final": "iang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "niāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "niáng",
          "char": "娘"
        },
        {
          "tone": 3,
          "pinyin_tone": "niǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "niàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "niang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "i",
          "ang"
        ],
        "auxiliary_chars": [
          "讷",
          "衣",
          "昂"
        ],
        "blend_method": "讷衣昂 → niang"
      }
    },
    {
      "pinyin": "ning",
      "initial": "n",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nīng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "níng",
          "char": "宁"
        },
        {
          "tone": 3,
          "pinyin_tone": "nǐng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nìng",
          "char": "宁"
        },
        {
          "tone": 5,
          "pinyin_tone": "ning",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ing"
        ],
        "auxiliary_chars": [
          "讷",
          "英"
        ],
        "blend_method": "讷英 → ning"
      }
    },
    {
      "pinyin": "nu",
      "initial": "n",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nǔ",
          "char": "努"
        },
        {
          "tone": 4,
          "pinyin_tone": "nù",
          "char": "怒"
        },
        {
          "tone": 5,
          "pinyin_tone": "nu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "u"
        ],
        "auxiliary_chars": [
          "讷",
          "乌"
        ],
        "blend_method": "讷乌 → nu"
      }
    },
    {
      "pinyin": "nuo",
      "initial": "n",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nuō",
          "char": "挪"
        },
        {
          "tone": 2,
          "pinyin_tone": "nuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nuò",
          "char": "诺"
        },
        {
          "tone": 5,
          "pinyin_tone": "nuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "讷",
          "乌",
          "喔"
        ],
        "blend_method": "讷乌喔 → nuo"
      }
    },
    {
      "pinyin": "nuan",
      "initial": "n",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nuān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nuǎn",
          "char": "暖"
        },
        {
          "tone": 4,
          "pinyin_tone": "nuàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "nuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "讷",
          "乌",
          "安"
        ],
        "blend_method": "讷乌安 → nuan"
      }
    },
    {
      "pinyin": "nv",
      "initial": "n",
      "final": "v",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nǖ",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nǘ",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nǚ",
          "char": "女"
        },
        {
          "tone": 4,
          "pinyin_tone": "nǜ",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "nv",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "v"
        ],
        "auxiliary_chars": [
          "讷",
          "迂"
        ],
        "blend_method": "讷迂 → nv"
      }
    },
    {
      "pinyin": "nve",
      "initial": "n",
      "final": "ve",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "nüē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "nüé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "nüě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "nüè",
          "char": "虐"
        },
        {
          "tone": 5,
          "pinyin_tone": "nve",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "n",
          "ve"
        ],
        "auxiliary_chars": [
          "讷",
          "约"
        ],
        "blend_method": "讷约 → nve"
      }
    },
    {
      "pinyin": "la",
      "initial": "l",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lā",
          "char": "拉"
        },
        {
          "tone": 2,
          "pinyin_tone": "lá",
          "char": "啦"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǎ",
          "char": "喇"
        },
        {
          "tone": 4,
          "pinyin_tone": "là",
          "char": "辣"
        },
        {
          "tone": 5,
          "pinyin_tone": "la",
          "char": "啦"
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "a"
        ],
        "auxiliary_chars": [
          "勒",
          "啊"
        ],
        "blend_method": "勒啊 → la"
      }
    },
    {
      "pinyin": "le",
      "initial": "l",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "lě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lè",
          "char": "乐"
        },
        {
          "tone": 5,
          "pinyin_tone": "le",
          "char": "了"
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "e"
        ],
        "auxiliary_chars": [
          "勒",
          "鹅"
        ],
        "blend_method": "勒鹅 → le"
      }
    },
    {
      "pinyin": "lo",
      "initial": "l",
      "final": "o",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ló",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "lǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "lo",
          "char": "咯"
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "o"
        ],
        "auxiliary_chars": [
          "勒",
          "喔"
        ],
        "blend_method": "勒喔 → lo"
      }
    },
    {
      "pinyin": "lai",
      "initial": "l",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lái",
          "char": "来"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lài",
          "char": "赖"
        },
        {
          "tone": 5,
          "pinyin_tone": "lai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ai"
        ],
        "auxiliary_chars": [
          "勒",
          "哀"
        ],
        "blend_method": "勒哀 → lai"
      }
    },
    {
      "pinyin": "lei",
      "initial": "l",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "léi",
          "char": "雷"
        },
        {
          "tone": 3,
          "pinyin_tone": "lěi",
          "char": "垒"
        },
        {
          "tone": 4,
          "pinyin_tone": "lèi",
          "char": "泪"
        },
        {
          "tone": 5,
          "pinyin_tone": "lei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ei"
        ],
        "auxiliary_chars": [
          "勒",
          "诶"
        ],
        "blend_method": "勒诶 → lei"
      }
    },
    {
      "pinyin": "lao",
      "initial": "l",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lāo",
          "char": "捞"
        },
        {
          "tone": 2,
          "pinyin_tone": "láo",
          "char": "劳"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǎo",
          "char": "老"
        },
        {
          "tone": 4,
          "pinyin_tone": "lào",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "lao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ao"
        ],
        "auxiliary_chars": [
          "勒",
          "熬"
        ],
        "blend_method": "勒熬 → lao"
      }
    },
    {
      "pinyin": "lou",
      "initial": "l",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lōu",
          "char": "搂"
        },
        {
          "tone": 2,
          "pinyin_tone": "lóu",
          "char": "楼"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǒu",
          "char": "篓"
        },
        {
          "tone": 4,
          "pinyin_tone": "lòu",
          "char": "漏"
        },
        {
          "tone": 5,
          "pinyin_tone": "lou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ou"
        ],
        "auxiliary_chars": [
          "勒",
          "欧"
        ],
        "blend_method": "勒欧 → lou"
      }
    },
    {
      "pinyin": "lan",
      "initial": "l",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lán",
          "char": "兰"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǎn",
          "char": "懒"
        },
        {
          "tone": 4,
          "pinyin_tone": "làn",
          "char": "烂"
        },
        {
          "tone": 5,
          "pinyin_tone": "lan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "an"
        ],
        "auxiliary_chars": [
          "勒",
          "安"
        ],
        "blend_method": "勒安 → lan"
      }
    },
    {
      "pinyin": "lang",
      "initial": "l",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "láng",
          "char": "郎"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "làng",
          "char": "浪"
        },
        {
          "tone": 5,
          "pinyin_tone": "lang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ang"
        ],
        "auxiliary_chars": [
          "勒",
          "昂"
        ],
        "blend_method": "勒昂 → lang"
      }
    },
    {
      "pinyin": "leng",
      "initial": "l",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "léng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "lěng",
          "char": "冷"
        },
        {
          "tone": 4,
          "pinyin_tone": "lèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "leng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "eng"
        ],
        "auxiliary_chars": [
          "勒",
          "鞥"
        ],
        "blend_method": "勒鞥 → leng"
      }
    },
    {
      "pinyin": "long",
      "initial": "l",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lōng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lóng",
          "char": "龙"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǒng",
          "char": "拢"
        },
        {
          "tone": 4,
          "pinyin_tone": "lòng",
          "char": "弄"
        },
        {
          "tone": 5,
          "pinyin_tone": "long",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ong"
        ],
        "auxiliary_chars": [
          "勒",
          "翁"
        ],
        "blend_method": "勒翁 → long"
      }
    },
    {
      "pinyin": "li",
      "initial": "l",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lí",
          "char": "离"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǐ",
          "char": "里"
        },
        {
          "tone": 4,
          "pinyin_tone": "lì",
          "char": "力"
        },
        {
          "tone": 5,
          "pinyin_tone": "li",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i"
        ],
        "auxiliary_chars": [
          "勒",
          "衣"
        ],
        "blend_method": "勒衣 → li"
      }
    },
    {
      "pinyin": "lia",
      "initial": "l",
      "final": "ia",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "liá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "liǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lià",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "lia",
          "char": "俩"
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "a"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "啊"
        ],
        "blend_method": "勒衣啊 → lia"
      }
    },
    {
      "pinyin": "lie",
      "initial": "l",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "liě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "liè",
          "char": "列"
        },
        {
          "tone": 5,
          "pinyin_tone": "lie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "e"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "鹅"
        ],
        "blend_method": "勒衣鹅 → lie"
      }
    },
    {
      "pinyin": "liao",
      "initial": "l",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "liáo",
          "char": "辽"
        },
        {
          "tone": 3,
          "pinyin_tone": "liǎo",
          "char": "了"
        },
        {
          "tone": 4,
          "pinyin_tone": "liào",
          "char": "料"
        },
        {
          "tone": 5,
          "pinyin_tone": "liao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "ao"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "熬"
        ],
        "blend_method": "勒衣熬 → liao"
      }
    },
    {
      "pinyin": "liu",
      "initial": "l",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liū",
          "char": "溜"
        },
        {
          "tone": 2,
          "pinyin_tone": "liú",
          "char": "流"
        },
        {
          "tone": 3,
          "pinyin_tone": "liǔ",
          "char": "柳"
        },
        {
          "tone": 4,
          "pinyin_tone": "liù",
          "char": "六"
        },
        {
          "tone": 5,
          "pinyin_tone": "liu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "u"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "乌"
        ],
        "blend_method": "勒衣乌 → liu"
      }
    },
    {
      "pinyin": "lian",
      "initial": "l",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lián",
          "char": "连"
        },
        {
          "tone": 3,
          "pinyin_tone": "liǎn",
          "char": "脸"
        },
        {
          "tone": 4,
          "pinyin_tone": "liàn",
          "char": "练"
        },
        {
          "tone": 5,
          "pinyin_tone": "lian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "an"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "安"
        ],
        "blend_method": "勒衣安 → lian"
      }
    },
    {
      "pinyin": "lin",
      "initial": "l",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "līn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lín",
          "char": "林"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǐn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lìn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "lin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "in"
        ],
        "auxiliary_chars": [
          "勒",
          "因"
        ],
        "blend_method": "勒因 → lin"
      }
    },
    {
      "pinyin": "liang",
      "initial": "l",
      "final": "iang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "liāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "liáng",
          "char": "良"
        },
        {
          "tone": 3,
          "pinyin_tone": "liǎng",
          "char": "两"
        },
        {
          "tone": 4,
          "pinyin_tone": "liàng",
          "char": "亮"
        },
        {
          "tone": 5,
          "pinyin_tone": "liang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "i",
          "ang"
        ],
        "auxiliary_chars": [
          "勒",
          "衣",
          "昂"
        ],
        "blend_method": "勒衣昂 → liang"
      }
    },
    {
      "pinyin": "ling",
      "initial": "l",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "līng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "líng",
          "char": "灵"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǐng",
          "char": "领"
        },
        {
          "tone": 4,
          "pinyin_tone": "lìng",
          "char": "令"
        },
        {
          "tone": 5,
          "pinyin_tone": "ling",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ing"
        ],
        "auxiliary_chars": [
          "勒",
          "英"
        ],
        "blend_method": "勒英 → ling"
      }
    },
    {
      "pinyin": "lu",
      "initial": "l",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lú",
          "char": "炉"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǔ",
          "char": "鲁"
        },
        {
          "tone": 4,
          "pinyin_tone": "lù",
          "char": "路"
        },
        {
          "tone": 5,
          "pinyin_tone": "lu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "u"
        ],
        "auxiliary_chars": [
          "勒",
          "乌"
        ],
        "blend_method": "勒乌 → lu"
      }
    },
    {
      "pinyin": "luo",
      "initial": "l",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "luō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "luó",
          "char": "罗"
        },
        {
          "tone": 3,
          "pinyin_tone": "luǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "luò",
          "char": "落"
        },
        {
          "tone": 5,
          "pinyin_tone": "luo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "勒",
          "乌",
          "喔"
        ],
        "blend_method": "勒乌喔 → luo"
      }
    },
    {
      "pinyin": "luan",
      "initial": "l",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "luān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "luán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "luǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "luàn",
          "char": "乱"
        },
        {
          "tone": 5,
          "pinyin_tone": "luan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "勒",
          "乌",
          "安"
        ],
        "blend_method": "勒乌安 → luan"
      }
    },
    {
      "pinyin": "lun",
      "initial": "l",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lún",
          "char": "轮"
        },
        {
          "tone": 3,
          "pinyin_tone": "lǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lùn",
          "char": "论"
        },
        {
          "tone": 5,
          "pinyin_tone": "lun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "un"
        ],
        "auxiliary_chars": [
          "勒",
          "温"
        ],
        "blend_method": "勒温 → lun"
      }
    },
    {
      "pinyin": "lv",
      "initial": "l",
      "final": "v",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lǖ",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lǘ",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "lǚ",
          "char": "吕"
        },
        {
          "tone": 4,
          "pinyin_tone": "lǜ",
          "char": "绿"
        },
        {
          "tone": 5,
          "pinyin_tone": "lv",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "v"
        ],
        "auxiliary_chars": [
          "勒",
          "迂"
        ],
        "blend_method": "勒迂 → lv"
      }
    },
    {
      "pinyin": "lve",
      "initial": "l",
      "final": "ve",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "lüē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "lüé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "lüě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "lüè",
          "char": "略"
        },
        {
          "tone": 5,
          "pinyin_tone": "lve",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "l",
          "ve"
        ],
        "auxiliary_chars": [
          "勒",
          "约"
        ],
        "blend_method": "勒约 → lve"
      }
    },
    {
      "pinyin": "ga",
      "initial": "g",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gā",
          "char": "嘎"
        },
        {
          "tone": 2,
          "pinyin_tone": "gá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ga",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "a"
        ],
        "auxiliary_chars": [
          "哥",
          "啊"
        ],
        "blend_method": "哥啊 → ga"
      }
    },
    {
      "pinyin": "ge",
      "initial": "g",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gē",
          "char": "歌"
        },
        {
          "tone": 2,
          "pinyin_tone": "gé",
          "char": "革"
        },
        {
          "tone": 3,
          "pinyin_tone": "gě",
          "char": "葛"
        },
        {
          "tone": 4,
          "pinyin_tone": "gè",
          "char": "个"
        },
        {
          "tone": 5,
          "pinyin_tone": "ge",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "e"
        ],
        "auxiliary_chars": [
          "哥",
          "鹅"
        ],
        "blend_method": "哥鹅 → ge"
      }
    },
    {
      "pinyin": "gai",
      "initial": "g",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gāi",
          "char": "该"
        },
        {
          "tone": 2,
          "pinyin_tone": "gái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gài",
          "char": "盖"
        },
        {
          "tone": 5,
          "pinyin_tone": "gai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ai"
        ],
        "auxiliary_chars": [
          "哥",
          "哀"
        ],
        "blend_method": "哥哀 → gai"
      }
    },
    {
      "pinyin": "gei",
      "initial": "g",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "géi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gěi",
          "char": "给"
        },
        {
          "tone": 4,
          "pinyin_tone": "gèi",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "gei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ei"
        ],
        "auxiliary_chars": [
          "哥",
          "诶"
        ],
        "blend_method": "哥诶 → gei"
      }
    },
    {
      "pinyin": "gao",
      "initial": "g",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gāo",
          "char": "高"
        },
        {
          "tone": 2,
          "pinyin_tone": "gáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gào",
          "char": "告"
        },
        {
          "tone": 5,
          "pinyin_tone": "gao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ao"
        ],
        "auxiliary_chars": [
          "哥",
          "熬"
        ],
        "blend_method": "哥熬 → gao"
      }
    },
    {
      "pinyin": "gou",
      "initial": "g",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gōu",
          "char": "沟"
        },
        {
          "tone": 2,
          "pinyin_tone": "góu",
          "char": "够"
        },
        {
          "tone": 3,
          "pinyin_tone": "gǒu",
          "char": "狗"
        },
        {
          "tone": 4,
          "pinyin_tone": "gòu",
          "char": "够"
        },
        {
          "tone": 5,
          "pinyin_tone": "gou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ou"
        ],
        "auxiliary_chars": [
          "哥",
          "欧"
        ],
        "blend_method": "哥欧 → gou"
      }
    },
    {
      "pinyin": "gan",
      "initial": "g",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gān",
          "char": "干"
        },
        {
          "tone": 2,
          "pinyin_tone": "gán",
          "char": "甘"
        },
        {
          "tone": 3,
          "pinyin_tone": "gǎn",
          "char": "敢"
        },
        {
          "tone": 4,
          "pinyin_tone": "gàn",
          "char": "干"
        },
        {
          "tone": 5,
          "pinyin_tone": "gan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "an"
        ],
        "auxiliary_chars": [
          "哥",
          "安"
        ],
        "blend_method": "哥安 → gan"
      }
    },
    {
      "pinyin": "gen",
      "initial": "g",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gēn",
          "char": "根"
        },
        {
          "tone": 2,
          "pinyin_tone": "gén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "gen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "en"
        ],
        "auxiliary_chars": [
          "哥",
          "恩"
        ],
        "blend_method": "哥恩 → gen"
      }
    },
    {
      "pinyin": "gang",
      "initial": "g",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gāng",
          "char": "刚"
        },
        {
          "tone": 2,
          "pinyin_tone": "gáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "gang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ang"
        ],
        "auxiliary_chars": [
          "哥",
          "昂"
        ],
        "blend_method": "哥昂 → gang"
      }
    },
    {
      "pinyin": "geng",
      "initial": "g",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gēng",
          "char": "耕"
        },
        {
          "tone": 2,
          "pinyin_tone": "géng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "gèng",
          "char": "更"
        },
        {
          "tone": 5,
          "pinyin_tone": "geng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "eng"
        ],
        "auxiliary_chars": [
          "哥",
          "鞥"
        ],
        "blend_method": "哥鞥 → geng"
      }
    },
    {
      "pinyin": "gong",
      "initial": "g",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gōng",
          "char": "工"
        },
        {
          "tone": 2,
          "pinyin_tone": "góng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǒng",
          "char": "巩"
        },
        {
          "tone": 4,
          "pinyin_tone": "gòng",
          "char": "共"
        },
        {
          "tone": 5,
          "pinyin_tone": "gong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "ong"
        ],
        "auxiliary_chars": [
          "哥",
          "翁"
        ],
        "blend_method": "哥翁 → gong"
      }
    },
    {
      "pinyin": "gu",
      "initial": "g",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gū",
          "char": "姑"
        },
        {
          "tone": 2,
          "pinyin_tone": "gú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǔ",
          "char": "古"
        },
        {
          "tone": 4,
          "pinyin_tone": "gù",
          "char": "故"
        },
        {
          "tone": 5,
          "pinyin_tone": "gu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u"
        ],
        "auxiliary_chars": [
          "哥",
          "乌"
        ],
        "blend_method": "哥乌 → gu"
      }
    },
    {
      "pinyin": "gua",
      "initial": "g",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guā",
          "char": "瓜"
        },
        {
          "tone": 2,
          "pinyin_tone": "guá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "guǎ",
          "char": "寡"
        },
        {
          "tone": 4,
          "pinyin_tone": "guà",
          "char": "挂"
        },
        {
          "tone": 5,
          "pinyin_tone": "gua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "啊"
        ],
        "blend_method": "哥乌啊 → gua"
      }
    },
    {
      "pinyin": "guo",
      "initial": "g",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guō",
          "char": "锅"
        },
        {
          "tone": 2,
          "pinyin_tone": "guó",
          "char": "国"
        },
        {
          "tone": 3,
          "pinyin_tone": "guǒ",
          "char": "果"
        },
        {
          "tone": 4,
          "pinyin_tone": "guò",
          "char": "过"
        },
        {
          "tone": 5,
          "pinyin_tone": "guo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "喔"
        ],
        "blend_method": "哥乌喔 → guo"
      }
    },
    {
      "pinyin": "guai",
      "initial": "g",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guāi",
          "char": "乖"
        },
        {
          "tone": 2,
          "pinyin_tone": "guái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "guǎi",
          "char": "拐"
        },
        {
          "tone": 4,
          "pinyin_tone": "guài",
          "char": "怪"
        },
        {
          "tone": 5,
          "pinyin_tone": "guai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "哀"
        ],
        "blend_method": "哥乌哀 → guai"
      }
    },
    {
      "pinyin": "gui",
      "initial": "g",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guī",
          "char": "归"
        },
        {
          "tone": 2,
          "pinyin_tone": "guí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "guǐ",
          "char": "鬼"
        },
        {
          "tone": 4,
          "pinyin_tone": "guì",
          "char": "贵"
        },
        {
          "tone": 5,
          "pinyin_tone": "gui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "衣"
        ],
        "blend_method": "哥乌衣 → gui"
      }
    },
    {
      "pinyin": "guan",
      "initial": "g",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guān",
          "char": "关"
        },
        {
          "tone": 2,
          "pinyin_tone": "guán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "guǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "guàn",
          "char": "惯"
        },
        {
          "tone": 5,
          "pinyin_tone": "guan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "安"
        ],
        "blend_method": "哥乌安 → guan"
      }
    },
    {
      "pinyin": "gun",
      "initial": "g",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "gūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "gún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "gǔn",
          "char": "滚"
        },
        {
          "tone": 4,
          "pinyin_tone": "gùn",
          "char": "棍"
        },
        {
          "tone": 5,
          "pinyin_tone": "gun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "un"
        ],
        "auxiliary_chars": [
          "哥",
          "温"
        ],
        "blend_method": "哥温 → gun"
      }
    },
    {
      "pinyin": "guang",
      "initial": "g",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "guāng",
          "char": "光"
        },
        {
          "tone": 2,
          "pinyin_tone": "guáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "guǎng",
          "char": "广"
        },
        {
          "tone": 4,
          "pinyin_tone": "guàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "guang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "g",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "哥",
          "乌",
          "昂"
        ],
        "blend_method": "哥乌昂 → guang"
      }
    },
    {
      "pinyin": "ka",
      "initial": "k",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kā",
          "char": "卡"
        },
        {
          "tone": 2,
          "pinyin_tone": "ká",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǎ",
          "char": "咔"
        },
        {
          "tone": 4,
          "pinyin_tone": "kà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ka",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "a"
        ],
        "auxiliary_chars": [
          "科",
          "啊"
        ],
        "blend_method": "科啊 → ka"
      }
    },
    {
      "pinyin": "ke",
      "initial": "k",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kē",
          "char": "科"
        },
        {
          "tone": 2,
          "pinyin_tone": "ké",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kě",
          "char": "可"
        },
        {
          "tone": 4,
          "pinyin_tone": "kè",
          "char": "课"
        },
        {
          "tone": 5,
          "pinyin_tone": "ke",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "e"
        ],
        "auxiliary_chars": [
          "科",
          "鹅"
        ],
        "blend_method": "科鹅 → ke"
      }
    },
    {
      "pinyin": "kai",
      "initial": "k",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kāi",
          "char": "开"
        },
        {
          "tone": 2,
          "pinyin_tone": "kái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kài",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "kai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ai"
        ],
        "auxiliary_chars": [
          "科",
          "哀"
        ],
        "blend_method": "科哀 → kai"
      }
    },
    {
      "pinyin": "kei",
      "initial": "k",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kéi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kěi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kèi",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "kei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ei"
        ],
        "auxiliary_chars": [
          "科",
          "诶"
        ],
        "blend_method": "科诶 → kei"
      }
    },
    {
      "pinyin": "kao",
      "initial": "k",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "káo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǎo",
          "char": "考"
        },
        {
          "tone": 4,
          "pinyin_tone": "kào",
          "char": "靠"
        },
        {
          "tone": 5,
          "pinyin_tone": "kao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ao"
        ],
        "auxiliary_chars": [
          "科",
          "熬"
        ],
        "blend_method": "科熬 → kao"
      }
    },
    {
      "pinyin": "kou",
      "initial": "k",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kōu",
          "char": "抠"
        },
        {
          "tone": 2,
          "pinyin_tone": "kóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǒu",
          "char": "口"
        },
        {
          "tone": 4,
          "pinyin_tone": "kòu",
          "char": "扣"
        },
        {
          "tone": 5,
          "pinyin_tone": "kou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ou"
        ],
        "auxiliary_chars": [
          "科",
          "欧"
        ],
        "blend_method": "科欧 → kou"
      }
    },
    {
      "pinyin": "kan",
      "initial": "k",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kān",
          "char": "看"
        },
        {
          "tone": 2,
          "pinyin_tone": "kán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǎn",
          "char": "砍"
        },
        {
          "tone": 4,
          "pinyin_tone": "kàn",
          "char": "看"
        },
        {
          "tone": 5,
          "pinyin_tone": "kan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "an"
        ],
        "auxiliary_chars": [
          "科",
          "安"
        ],
        "blend_method": "科安 → kan"
      }
    },
    {
      "pinyin": "ken",
      "initial": "k",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kěn",
          "char": "肯"
        },
        {
          "tone": 4,
          "pinyin_tone": "kèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ken",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "en"
        ],
        "auxiliary_chars": [
          "科",
          "恩"
        ],
        "blend_method": "科恩 → ken"
      }
    },
    {
      "pinyin": "kang",
      "initial": "k",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "káng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kàng",
          "char": "抗"
        },
        {
          "tone": 5,
          "pinyin_tone": "kang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ang"
        ],
        "auxiliary_chars": [
          "科",
          "昂"
        ],
        "blend_method": "科昂 → kang"
      }
    },
    {
      "pinyin": "keng",
      "initial": "k",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kēng",
          "char": "坑"
        },
        {
          "tone": 2,
          "pinyin_tone": "kéng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "keng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "eng"
        ],
        "auxiliary_chars": [
          "科",
          "鞥"
        ],
        "blend_method": "科鞥 → keng"
      }
    },
    {
      "pinyin": "kong",
      "initial": "k",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kōng",
          "char": "空"
        },
        {
          "tone": 2,
          "pinyin_tone": "kóng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǒng",
          "char": "孔"
        },
        {
          "tone": 4,
          "pinyin_tone": "kòng",
          "char": "控"
        },
        {
          "tone": 5,
          "pinyin_tone": "kong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "ong"
        ],
        "auxiliary_chars": [
          "科",
          "翁"
        ],
        "blend_method": "科翁 → kong"
      }
    },
    {
      "pinyin": "ku",
      "initial": "k",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kū",
          "char": "哭"
        },
        {
          "tone": 2,
          "pinyin_tone": "kú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǔ",
          "char": "苦"
        },
        {
          "tone": 4,
          "pinyin_tone": "kù",
          "char": "酷"
        },
        {
          "tone": 5,
          "pinyin_tone": "ku",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u"
        ],
        "auxiliary_chars": [
          "科",
          "乌"
        ],
        "blend_method": "科乌 → ku"
      }
    },
    {
      "pinyin": "kua",
      "initial": "k",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kuá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǎ",
          "char": "垮"
        },
        {
          "tone": 4,
          "pinyin_tone": "kuà",
          "char": "跨"
        },
        {
          "tone": 5,
          "pinyin_tone": "kua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "啊"
        ],
        "blend_method": "科乌啊 → kua"
      }
    },
    {
      "pinyin": "kuo",
      "initial": "k",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kuò",
          "char": "阔"
        },
        {
          "tone": 5,
          "pinyin_tone": "kuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "喔"
        ],
        "blend_method": "科乌喔 → kuo"
      }
    },
    {
      "pinyin": "kuai",
      "initial": "k",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kuái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kuài",
          "char": "快"
        },
        {
          "tone": 5,
          "pinyin_tone": "kuai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "哀"
        ],
        "blend_method": "科乌哀 → kuai"
      }
    },
    {
      "pinyin": "kui",
      "initial": "k",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuī",
          "char": "亏"
        },
        {
          "tone": 2,
          "pinyin_tone": "kuí",
          "char": "葵"
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kuì",
          "char": "溃"
        },
        {
          "tone": 5,
          "pinyin_tone": "kui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "衣"
        ],
        "blend_method": "科乌衣 → kui"
      }
    },
    {
      "pinyin": "kuan",
      "initial": "k",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǎn",
          "char": "款"
        },
        {
          "tone": 4,
          "pinyin_tone": "kuàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "kuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "安"
        ],
        "blend_method": "科乌安 → kuan"
      }
    },
    {
      "pinyin": "kun",
      "initial": "k",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kūn",
          "char": "昆"
        },
        {
          "tone": 2,
          "pinyin_tone": "kún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "kǔn",
          "char": "捆"
        },
        {
          "tone": 4,
          "pinyin_tone": "kùn",
          "char": "困"
        },
        {
          "tone": 5,
          "pinyin_tone": "kun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "un"
        ],
        "auxiliary_chars": [
          "科",
          "温"
        ],
        "blend_method": "科温 → kun"
      }
    },
    {
      "pinyin": "kuang",
      "initial": "k",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "kuāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "kuáng",
          "char": "狂"
        },
        {
          "tone": 3,
          "pinyin_tone": "kuǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "kuàng",
          "char": "况"
        },
        {
          "tone": 5,
          "pinyin_tone": "kuang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "k",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "科",
          "乌",
          "昂"
        ],
        "blend_method": "科乌昂 → kuang"
      }
    },
    {
      "pinyin": "ha",
      "initial": "h",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hā",
          "char": "哈"
        },
        {
          "tone": 2,
          "pinyin_tone": "há",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "hǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ha",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "a"
        ],
        "auxiliary_chars": [
          "喝",
          "啊"
        ],
        "blend_method": "喝啊 → ha"
      }
    },
    {
      "pinyin": "he",
      "initial": "h",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hē",
          "char": "喝"
        },
        {
          "tone": 2,
          "pinyin_tone": "hé",
          "char": "和"
        },
        {
          "tone": 3,
          "pinyin_tone": "hě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hè",
          "char": "贺"
        },
        {
          "tone": 5,
          "pinyin_tone": "he",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "e"
        ],
        "auxiliary_chars": [
          "喝",
          "鹅"
        ],
        "blend_method": "喝鹅 → he"
      }
    },
    {
      "pinyin": "hai",
      "initial": "h",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "hái",
          "char": "还"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǎi",
          "char": "海"
        },
        {
          "tone": 4,
          "pinyin_tone": "hài",
          "char": "害"
        },
        {
          "tone": 5,
          "pinyin_tone": "hai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ai"
        ],
        "auxiliary_chars": [
          "喝",
          "哀"
        ],
        "blend_method": "喝哀 → hai"
      }
    },
    {
      "pinyin": "hei",
      "initial": "h",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hēi",
          "char": "嘿"
        },
        {
          "tone": 2,
          "pinyin_tone": "héi",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "hěi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hèi",
          "char": "黑"
        },
        {
          "tone": 5,
          "pinyin_tone": "hei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ei"
        ],
        "auxiliary_chars": [
          "喝",
          "诶"
        ],
        "blend_method": "喝诶 → hei"
      }
    },
    {
      "pinyin": "hao",
      "initial": "h",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hāo",
          "char": "蒿"
        },
        {
          "tone": 2,
          "pinyin_tone": "háo",
          "char": "豪"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǎo",
          "char": "好"
        },
        {
          "tone": 4,
          "pinyin_tone": "hào",
          "char": "号"
        },
        {
          "tone": 5,
          "pinyin_tone": "hao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ao"
        ],
        "auxiliary_chars": [
          "喝",
          "熬"
        ],
        "blend_method": "喝熬 → hao"
      }
    },
    {
      "pinyin": "hou",
      "initial": "h",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "hóu",
          "char": "侯"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǒu",
          "char": "吼"
        },
        {
          "tone": 4,
          "pinyin_tone": "hòu",
          "char": "后"
        },
        {
          "tone": 5,
          "pinyin_tone": "hou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ou"
        ],
        "auxiliary_chars": [
          "喝",
          "欧"
        ],
        "blend_method": "喝欧 → hou"
      }
    },
    {
      "pinyin": "han",
      "initial": "h",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hān",
          "char": "酣"
        },
        {
          "tone": 2,
          "pinyin_tone": "hán",
          "char": "含"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǎn",
          "char": "喊"
        },
        {
          "tone": 4,
          "pinyin_tone": "hàn",
          "char": "汉"
        },
        {
          "tone": 5,
          "pinyin_tone": "han",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "an"
        ],
        "auxiliary_chars": [
          "喝",
          "安"
        ],
        "blend_method": "喝安 → han"
      }
    },
    {
      "pinyin": "hen",
      "initial": "h",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "hén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "hěn",
          "char": "很"
        },
        {
          "tone": 4,
          "pinyin_tone": "hèn",
          "char": "恨"
        },
        {
          "tone": 5,
          "pinyin_tone": "hen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "en"
        ],
        "auxiliary_chars": [
          "喝",
          "恩"
        ],
        "blend_method": "喝恩 → hen"
      }
    },
    {
      "pinyin": "hang",
      "initial": "h",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "háng",
          "char": "航"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "hang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ang"
        ],
        "auxiliary_chars": [
          "喝",
          "昂"
        ],
        "blend_method": "喝昂 → hang"
      }
    },
    {
      "pinyin": "heng",
      "initial": "h",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hēng",
          "char": "哼"
        },
        {
          "tone": 2,
          "pinyin_tone": "héng",
          "char": "横"
        },
        {
          "tone": 3,
          "pinyin_tone": "hěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "heng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "eng"
        ],
        "auxiliary_chars": [
          "喝",
          "鞥"
        ],
        "blend_method": "喝鞥 → heng"
      }
    },
    {
      "pinyin": "hong",
      "initial": "h",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hōng",
          "char": "轰"
        },
        {
          "tone": 2,
          "pinyin_tone": "hóng",
          "char": "红"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "hong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "ong"
        ],
        "auxiliary_chars": [
          "喝",
          "翁"
        ],
        "blend_method": "喝翁 → hong"
      }
    },
    {
      "pinyin": "hu",
      "initial": "h",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hū",
          "char": "呼"
        },
        {
          "tone": 2,
          "pinyin_tone": "hú",
          "char": "胡"
        },
        {
          "tone": 3,
          "pinyin_tone": "hǔ",
          "char": "虎"
        },
        {
          "tone": 4,
          "pinyin_tone": "hù",
          "char": "户"
        },
        {
          "tone": 5,
          "pinyin_tone": "hu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u"
        ],
        "auxiliary_chars": [
          "喝",
          "乌"
        ],
        "blend_method": "喝乌 → hu"
      }
    },
    {
      "pinyin": "hua",
      "initial": "h",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huā",
          "char": "花"
        },
        {
          "tone": 2,
          "pinyin_tone": "huá",
          "char": "华"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "huà",
          "char": "画"
        },
        {
          "tone": 5,
          "pinyin_tone": "hua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "啊"
        ],
        "blend_method": "喝乌啊 → hua"
      }
    },
    {
      "pinyin": "huo",
      "initial": "h",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "huó",
          "char": "活"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǒ",
          "char": "火"
        },
        {
          "tone": 4,
          "pinyin_tone": "huò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "huo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "喔"
        ],
        "blend_method": "喝乌喔 → huo"
      }
    },
    {
      "pinyin": "huai",
      "initial": "h",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "huái",
          "char": "怀"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "huài",
          "char": "坏"
        },
        {
          "tone": 5,
          "pinyin_tone": "huai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "哀"
        ],
        "blend_method": "喝乌哀 → huai"
      }
    },
    {
      "pinyin": "hui",
      "initial": "h",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huī",
          "char": "灰"
        },
        {
          "tone": 2,
          "pinyin_tone": "huí",
          "char": "回"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "huì",
          "char": "会"
        },
        {
          "tone": 5,
          "pinyin_tone": "hui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "衣"
        ],
        "blend_method": "喝乌衣 → hui"
      }
    },
    {
      "pinyin": "huan",
      "initial": "h",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huān",
          "char": "欢"
        },
        {
          "tone": 2,
          "pinyin_tone": "huán",
          "char": "环"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǎn",
          "char": "缓"
        },
        {
          "tone": 4,
          "pinyin_tone": "huàn",
          "char": "换"
        },
        {
          "tone": 5,
          "pinyin_tone": "huan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "安"
        ],
        "blend_method": "喝乌安 → huan"
      }
    },
    {
      "pinyin": "hun",
      "initial": "h",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "hūn",
          "char": "昏"
        },
        {
          "tone": 2,
          "pinyin_tone": "hún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "hǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "hùn",
          "char": "混"
        },
        {
          "tone": 5,
          "pinyin_tone": "hun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "un"
        ],
        "auxiliary_chars": [
          "喝",
          "温"
        ],
        "blend_method": "喝温 → hun"
      }
    },
    {
      "pinyin": "huang",
      "initial": "h",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "huāng",
          "char": "荒"
        },
        {
          "tone": 2,
          "pinyin_tone": "huáng",
          "char": "黄"
        },
        {
          "tone": 3,
          "pinyin_tone": "huǎng",
          "char": "恍"
        },
        {
          "tone": 4,
          "pinyin_tone": "huàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "huang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "h",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "喝",
          "乌",
          "昂"
        ],
        "blend_method": "喝乌昂 → huang"
      }
    },
    {
      "pinyin": "ji",
      "initial": "j",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jī",
          "char": "机"
        },
        {
          "tone": 2,
          "pinyin_tone": "jí",
          "char": "及"
        },
        {
          "tone": 3,
          "pinyin_tone": "jǐ",
          "char": "几"
        },
        {
          "tone": 4,
          "pinyin_tone": "jì",
          "char": "记"
        },
        {
          "tone": 5,
          "pinyin_tone": "ji",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "i"
        ],
        "auxiliary_chars": [
          "基",
          "衣"
        ],
        "blend_method": "基衣 → ji"
      }
    },
    {
      "pinyin": "jia",
      "initial": "j",
      "final": "ia",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiā",
          "char": "家"
        },
        {
          "tone": 2,
          "pinyin_tone": "jiá",
          "char": "夹"
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǎ",
          "char": "甲"
        },
        {
          "tone": 4,
          "pinyin_tone": "jià",
          "char": "价"
        },
        {
          "tone": 5,
          "pinyin_tone": "jia",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ia"
        ],
        "auxiliary_chars": [
          "基",
          "呀"
        ],
        "blend_method": "基呀 → jia"
      }
    },
    {
      "pinyin": "jie",
      "initial": "j",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiē",
          "char": "接"
        },
        {
          "tone": 2,
          "pinyin_tone": "jié",
          "char": "节"
        },
        {
          "tone": 3,
          "pinyin_tone": "jiě",
          "char": "姐"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiè",
          "char": "借"
        },
        {
          "tone": 5,
          "pinyin_tone": "jie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ie"
        ],
        "auxiliary_chars": [
          "基",
          "耶"
        ],
        "blend_method": "基耶 → jie"
      }
    },
    {
      "pinyin": "jiao",
      "initial": "j",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiāo",
          "char": "交"
        },
        {
          "tone": 2,
          "pinyin_tone": "jiáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǎo",
          "char": "脚"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiào",
          "char": "叫"
        },
        {
          "tone": 5,
          "pinyin_tone": "jiao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "iao"
        ],
        "auxiliary_chars": [
          "基",
          "腰"
        ],
        "blend_method": "基腰 → jiao"
      }
    },
    {
      "pinyin": "jiu",
      "initial": "j",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiū",
          "char": "纠"
        },
        {
          "tone": 2,
          "pinyin_tone": "jiú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǔ",
          "char": "九"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiù",
          "char": "就"
        },
        {
          "tone": 5,
          "pinyin_tone": "jiu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "iu"
        ],
        "auxiliary_chars": [
          "基",
          "优"
        ],
        "blend_method": "基优 → jiu"
      }
    },
    {
      "pinyin": "jian",
      "initial": "j",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiān",
          "char": "坚"
        },
        {
          "tone": 2,
          "pinyin_tone": "jián",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǎn",
          "char": "减"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiàn",
          "char": "见"
        },
        {
          "tone": 5,
          "pinyin_tone": "jian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ian"
        ],
        "auxiliary_chars": [
          "基",
          "烟"
        ],
        "blend_method": "基烟 → jian"
      }
    },
    {
      "pinyin": "jin",
      "initial": "j",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jīn",
          "char": "金"
        },
        {
          "tone": 2,
          "pinyin_tone": "jín",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jǐn",
          "char": "紧"
        },
        {
          "tone": 4,
          "pinyin_tone": "jìn",
          "char": "进"
        },
        {
          "tone": 5,
          "pinyin_tone": "jin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "in"
        ],
        "auxiliary_chars": [
          "基",
          "因"
        ],
        "blend_method": "基因 → jin"
      }
    },
    {
      "pinyin": "jiang",
      "initial": "j",
      "final": "iang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiāng",
          "char": "江"
        },
        {
          "tone": 2,
          "pinyin_tone": "jiáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǎng",
          "char": "讲"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiàng",
          "char": "将"
        },
        {
          "tone": 5,
          "pinyin_tone": "jiang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "iang"
        ],
        "auxiliary_chars": [
          "基",
          "央"
        ],
        "blend_method": "基央 → jiang"
      }
    },
    {
      "pinyin": "jing",
      "initial": "j",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jīng",
          "char": "京"
        },
        {
          "tone": 2,
          "pinyin_tone": "jíng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jǐng",
          "char": "井"
        },
        {
          "tone": 4,
          "pinyin_tone": "jìng",
          "char": "镜"
        },
        {
          "tone": 5,
          "pinyin_tone": "jing",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ing"
        ],
        "auxiliary_chars": [
          "基",
          "英"
        ],
        "blend_method": "基英 → jing"
      }
    },
    {
      "pinyin": "jiong",
      "initial": "j",
      "final": "iong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jiōng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "jióng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jiǒng",
          "char": "窘"
        },
        {
          "tone": 4,
          "pinyin_tone": "jiòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "jiong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "iong"
        ],
        "auxiliary_chars": [
          "基",
          "雍"
        ],
        "blend_method": "基雍 → jiong"
      }
    },
    {
      "pinyin": "ju",
      "initial": "j",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jū",
          "char": "居"
        },
        {
          "tone": 2,
          "pinyin_tone": "jú",
          "char": "局"
        },
        {
          "tone": 3,
          "pinyin_tone": "jǔ",
          "char": "举"
        },
        {
          "tone": 4,
          "pinyin_tone": "jù",
          "char": "句"
        },
        {
          "tone": 5,
          "pinyin_tone": "ju",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ü"
        ],
        "auxiliary_chars": [
          "基",
          "迂"
        ],
        "blend_method": "基迂 → ju"
      }
    },
    {
      "pinyin": "jue",
      "initial": "j",
      "final": "ue",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "juē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "jué",
          "char": "决"
        },
        {
          "tone": 3,
          "pinyin_tone": "juě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "juè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "jue",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ü",
          "e"
        ],
        "auxiliary_chars": [
          "基",
          "迂",
          "鹅"
        ],
        "blend_method": "基迂鹅 → jue"
      }
    },
    {
      "pinyin": "juan",
      "initial": "j",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "juān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "juán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "juǎn",
          "char": "卷"
        },
        {
          "tone": 4,
          "pinyin_tone": "juàn",
          "char": "倦"
        },
        {
          "tone": 5,
          "pinyin_tone": "juan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ü",
          "an"
        ],
        "auxiliary_chars": [
          "基",
          "迂",
          "安"
        ],
        "blend_method": "基迂安 → juan"
      }
    },
    {
      "pinyin": "jun",
      "initial": "j",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "jūn",
          "char": "军"
        },
        {
          "tone": 2,
          "pinyin_tone": "jún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "jǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "jùn",
          "char": "俊"
        },
        {
          "tone": 5,
          "pinyin_tone": "jun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "j",
          "ü",
          "n"
        ],
        "auxiliary_chars": [
          "基",
          "迂",
          "温"
        ],
        "blend_method": "基迂温 → jun"
      }
    },
    {
      "pinyin": "qi",
      "initial": "q",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qī",
          "char": "七"
        },
        {
          "tone": 2,
          "pinyin_tone": "qí",
          "char": "奇"
        },
        {
          "tone": 3,
          "pinyin_tone": "qǐ",
          "char": "起"
        },
        {
          "tone": 4,
          "pinyin_tone": "qì",
          "char": "气"
        },
        {
          "tone": 5,
          "pinyin_tone": "qi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "i"
        ],
        "auxiliary_chars": [
          "七",
          "衣"
        ],
        "blend_method": "七衣 → qi"
      }
    },
    {
      "pinyin": "qia",
      "initial": "q",
      "final": "ia",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "qiá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qià",
          "char": "恰"
        },
        {
          "tone": 5,
          "pinyin_tone": "qia",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ia"
        ],
        "auxiliary_chars": [
          "七",
          "呀"
        ],
        "blend_method": "七呀 → qia"
      }
    },
    {
      "pinyin": "qie",
      "initial": "q",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "qié",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "qiě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qiè",
          "char": "切"
        },
        {
          "tone": 5,
          "pinyin_tone": "qie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ie"
        ],
        "auxiliary_chars": [
          "七",
          "耶"
        ],
        "blend_method": "七耶 → qie"
      }
    },
    {
      "pinyin": "qiao",
      "initial": "q",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiāo",
          "char": "敲"
        },
        {
          "tone": 2,
          "pinyin_tone": "qiáo",
          "char": "桥"
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǎo",
          "char": "巧"
        },
        {
          "tone": 4,
          "pinyin_tone": "qiào",
          "char": "翘"
        },
        {
          "tone": 5,
          "pinyin_tone": "qiao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "iao"
        ],
        "auxiliary_chars": [
          "七",
          "腰"
        ],
        "blend_method": "七腰 → qiao"
      }
    },
    {
      "pinyin": "qiu",
      "initial": "q",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiū",
          "char": "秋"
        },
        {
          "tone": 2,
          "pinyin_tone": "qiú",
          "char": "球"
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qiù",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "qiu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "iu"
        ],
        "auxiliary_chars": [
          "七",
          "优"
        ],
        "blend_method": "七优 → qiu"
      }
    },
    {
      "pinyin": "qian",
      "initial": "q",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiān",
          "char": "千"
        },
        {
          "tone": 2,
          "pinyin_tone": "qián",
          "char": "前"
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǎn",
          "char": "浅"
        },
        {
          "tone": 4,
          "pinyin_tone": "qiàn",
          "char": "欠"
        },
        {
          "tone": 5,
          "pinyin_tone": "qian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ian"
        ],
        "auxiliary_chars": [
          "七",
          "烟"
        ],
        "blend_method": "七烟 → qian"
      }
    },
    {
      "pinyin": "qin",
      "initial": "q",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qīn",
          "char": "亲"
        },
        {
          "tone": 2,
          "pinyin_tone": "qín",
          "char": "秦"
        },
        {
          "tone": 3,
          "pinyin_tone": "qǐn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qìn",
          "char": "勤"
        },
        {
          "tone": 5,
          "pinyin_tone": "qin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "in"
        ],
        "auxiliary_chars": [
          "七",
          "因"
        ],
        "blend_method": "七因 → qin"
      }
    },
    {
      "pinyin": "qiang",
      "initial": "q",
      "final": "iang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiāng",
          "char": "枪"
        },
        {
          "tone": 2,
          "pinyin_tone": "qiáng",
          "char": "强"
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qiàng",
          "char": "强"
        },
        {
          "tone": 5,
          "pinyin_tone": "qiang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "iang"
        ],
        "auxiliary_chars": [
          "七",
          "央"
        ],
        "blend_method": "七央 → qiang"
      }
    },
    {
      "pinyin": "qing",
      "initial": "q",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qīng",
          "char": "清"
        },
        {
          "tone": 2,
          "pinyin_tone": "qíng",
          "char": "情"
        },
        {
          "tone": 3,
          "pinyin_tone": "qǐng",
          "char": "请"
        },
        {
          "tone": 4,
          "pinyin_tone": "qìng",
          "char": "庆"
        },
        {
          "tone": 5,
          "pinyin_tone": "qing",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ing"
        ],
        "auxiliary_chars": [
          "七",
          "英"
        ],
        "blend_method": "七英 → qing"
      }
    },
    {
      "pinyin": "qiong",
      "initial": "q",
      "final": "iong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qiōng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "qióng",
          "char": "穷"
        },
        {
          "tone": 3,
          "pinyin_tone": "qiǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qiòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "qiong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "iong"
        ],
        "auxiliary_chars": [
          "七",
          "雍"
        ],
        "blend_method": "七雍 → qiong"
      }
    },
    {
      "pinyin": "qu",
      "initial": "q",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qū",
          "char": "区"
        },
        {
          "tone": 2,
          "pinyin_tone": "qú",
          "char": "渠"
        },
        {
          "tone": 3,
          "pinyin_tone": "qǔ",
          "char": "取"
        },
        {
          "tone": 4,
          "pinyin_tone": "qù",
          "char": "去"
        },
        {
          "tone": 5,
          "pinyin_tone": "qu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ü"
        ],
        "auxiliary_chars": [
          "七",
          "迂"
        ],
        "blend_method": "七迂 → qu"
      }
    },
    {
      "pinyin": "que",
      "initial": "q",
      "final": "ue",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "quē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "qué",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "quě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "què",
          "char": "确"
        },
        {
          "tone": 5,
          "pinyin_tone": "que",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ü",
          "e"
        ],
        "auxiliary_chars": [
          "七",
          "迂",
          "鹅"
        ],
        "blend_method": "七迂鹅 → que"
      }
    },
    {
      "pinyin": "quan",
      "initial": "q",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "quān",
          "char": "圈"
        },
        {
          "tone": 2,
          "pinyin_tone": "quán",
          "char": "全"
        },
        {
          "tone": 3,
          "pinyin_tone": "quǎn",
          "char": "犬"
        },
        {
          "tone": 4,
          "pinyin_tone": "quàn",
          "char": "劝"
        },
        {
          "tone": 5,
          "pinyin_tone": "quan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ü",
          "an"
        ],
        "auxiliary_chars": [
          "七",
          "迂",
          "安"
        ],
        "blend_method": "七迂安 → quan"
      }
    },
    {
      "pinyin": "qun",
      "initial": "q",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "qūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "qún",
          "char": "群"
        },
        {
          "tone": 3,
          "pinyin_tone": "qǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "qùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "qun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "q",
          "ü",
          "n"
        ],
        "auxiliary_chars": [
          "七",
          "迂",
          "温"
        ],
        "blend_method": "七迂温 → qun"
      }
    },
    {
      "pinyin": "xi",
      "initial": "x",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xī",
          "char": "西"
        },
        {
          "tone": 2,
          "pinyin_tone": "xí",
          "char": "习"
        },
        {
          "tone": 3,
          "pinyin_tone": "xǐ",
          "char": "洗"
        },
        {
          "tone": 4,
          "pinyin_tone": "xì",
          "char": "系"
        },
        {
          "tone": 5,
          "pinyin_tone": "xi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "i"
        ],
        "auxiliary_chars": [
          "西",
          "衣"
        ],
        "blend_method": "西衣 → xi"
      }
    },
    {
      "pinyin": "xia",
      "initial": "x",
      "final": "ia",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiā",
          "char": "虾"
        },
        {
          "tone": 2,
          "pinyin_tone": "xiá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xià",
          "char": "下"
        },
        {
          "tone": 5,
          "pinyin_tone": "xia",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ia"
        ],
        "auxiliary_chars": [
          "西",
          "呀"
        ],
        "blend_method": "西呀 → xia"
      }
    },
    {
      "pinyin": "xie",
      "initial": "x",
      "final": "ie",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "xié",
          "char": "协"
        },
        {
          "tone": 3,
          "pinyin_tone": "xiě",
          "char": "写"
        },
        {
          "tone": 4,
          "pinyin_tone": "xiè",
          "char": "谢"
        },
        {
          "tone": 5,
          "pinyin_tone": "xie",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ie"
        ],
        "auxiliary_chars": [
          "西",
          "耶"
        ],
        "blend_method": "西耶 → xie"
      }
    },
    {
      "pinyin": "xiao",
      "initial": "x",
      "final": "iao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiāo",
          "char": "消"
        },
        {
          "tone": 2,
          "pinyin_tone": "xiáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǎo",
          "char": "小"
        },
        {
          "tone": 4,
          "pinyin_tone": "xiào",
          "char": "笑"
        },
        {
          "tone": 5,
          "pinyin_tone": "xiao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "iao"
        ],
        "auxiliary_chars": [
          "西",
          "腰"
        ],
        "blend_method": "西腰 → xiao"
      }
    },
    {
      "pinyin": "xiu",
      "initial": "x",
      "final": "iu",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiū",
          "char": "修"
        },
        {
          "tone": 2,
          "pinyin_tone": "xiú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xiù",
          "char": "秀"
        },
        {
          "tone": 5,
          "pinyin_tone": "xiu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "iu"
        ],
        "auxiliary_chars": [
          "西",
          "优"
        ],
        "blend_method": "西优 → xiu"
      }
    },
    {
      "pinyin": "xian",
      "initial": "x",
      "final": "ian",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiān",
          "char": "先"
        },
        {
          "tone": 2,
          "pinyin_tone": "xián",
          "char": "贤"
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǎn",
          "char": "显"
        },
        {
          "tone": 4,
          "pinyin_tone": "xiàn",
          "char": "现"
        },
        {
          "tone": 5,
          "pinyin_tone": "xian",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ian"
        ],
        "auxiliary_chars": [
          "西",
          "烟"
        ],
        "blend_method": "西烟 → xian"
      }
    },
    {
      "pinyin": "xin",
      "initial": "x",
      "final": "in",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xīn",
          "char": "新"
        },
        {
          "tone": 2,
          "pinyin_tone": "xín",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xǐn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xìn",
          "char": "信"
        },
        {
          "tone": 5,
          "pinyin_tone": "xin",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "in"
        ],
        "auxiliary_chars": [
          "西",
          "因"
        ],
        "blend_method": "西因 → xin"
      }
    },
    {
      "pinyin": "xiang",
      "initial": "x",
      "final": "iang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiāng",
          "char": "香"
        },
        {
          "tone": 2,
          "pinyin_tone": "xiáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǎng",
          "char": "想"
        },
        {
          "tone": 4,
          "pinyin_tone": "xiàng",
          "char": "象"
        },
        {
          "tone": 5,
          "pinyin_tone": "xiang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "iang"
        ],
        "auxiliary_chars": [
          "西",
          "央"
        ],
        "blend_method": "西央 → xiang"
      }
    },
    {
      "pinyin": "xing",
      "initial": "x",
      "final": "ing",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xīng",
          "char": "星"
        },
        {
          "tone": 2,
          "pinyin_tone": "xíng",
          "char": "行"
        },
        {
          "tone": 3,
          "pinyin_tone": "xǐng",
          "char": "醒"
        },
        {
          "tone": 4,
          "pinyin_tone": "xìng",
          "char": "性"
        },
        {
          "tone": 5,
          "pinyin_tone": "xing",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ing"
        ],
        "auxiliary_chars": [
          "西",
          "英"
        ],
        "blend_method": "西英 → xing"
      }
    },
    {
      "pinyin": "xiong",
      "initial": "x",
      "final": "iong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xiōng",
          "char": "凶"
        },
        {
          "tone": 2,
          "pinyin_tone": "xióng",
          "char": "熊"
        },
        {
          "tone": 3,
          "pinyin_tone": "xiǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xiòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "xiong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "iong"
        ],
        "auxiliary_chars": [
          "西",
          "雍"
        ],
        "blend_method": "西雍 → xiong"
      }
    },
    {
      "pinyin": "xu",
      "initial": "x",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xū",
          "char": "虚"
        },
        {
          "tone": 2,
          "pinyin_tone": "xú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xǔ",
          "char": "许"
        },
        {
          "tone": 4,
          "pinyin_tone": "xù",
          "char": "续"
        },
        {
          "tone": 5,
          "pinyin_tone": "xu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ü"
        ],
        "auxiliary_chars": [
          "西",
          "迂"
        ],
        "blend_method": "西迂 → xu"
      }
    },
    {
      "pinyin": "xue",
      "initial": "x",
      "final": "ue",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xuē",
          "char": "靴"
        },
        {
          "tone": 2,
          "pinyin_tone": "xué",
          "char": "学"
        },
        {
          "tone": 3,
          "pinyin_tone": "xuě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xuè",
          "char": "雪"
        },
        {
          "tone": 5,
          "pinyin_tone": "xue",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ü",
          "e"
        ],
        "auxiliary_chars": [
          "西",
          "迂",
          "鹅"
        ],
        "blend_method": "西迂鹅 → xue"
      }
    },
    {
      "pinyin": "xuan",
      "initial": "x",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xuān",
          "char": "宣"
        },
        {
          "tone": 2,
          "pinyin_tone": "xuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "xuǎn",
          "char": "选"
        },
        {
          "tone": 4,
          "pinyin_tone": "xuàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "xuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ü",
          "an"
        ],
        "auxiliary_chars": [
          "西",
          "迂",
          "安"
        ],
        "blend_method": "西迂安 → xuan"
      }
    },
    {
      "pinyin": "xun",
      "initial": "x",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "xūn",
          "char": "熏"
        },
        {
          "tone": 2,
          "pinyin_tone": "xún",
          "char": "巡"
        },
        {
          "tone": 3,
          "pinyin_tone": "xǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "xùn",
          "char": "训"
        },
        {
          "tone": 5,
          "pinyin_tone": "xun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "x",
          "ü",
          "n"
        ],
        "auxiliary_chars": [
          "西",
          "迂",
          "温"
        ],
        "blend_method": "西迂温 → xun"
      }
    },
    {
      "pinyin": "zhi",
      "initial": "zh",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhī",
          "char": "知"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhí",
          "char": "直"
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǐ",
          "char": "纸"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhì",
          "char": "至"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "i"
        ],
        "auxiliary_chars": [
          "知",
          "衣"
        ],
        "blend_method": "知衣 → zhi"
      }
    },
    {
      "pinyin": "zha",
      "initial": "zh",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhā",
          "char": "扎"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǎ",
          "char": "炸"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhà",
          "char": "炸"
        },
        {
          "tone": 5,
          "pinyin_tone": "zha",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "a"
        ],
        "auxiliary_chars": [
          "知",
          "啊"
        ],
        "blend_method": "知啊 → zha"
      }
    },
    {
      "pinyin": "zhe",
      "initial": "zh",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhē",
          "char": "遮"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhé",
          "char": "折"
        },
        {
          "tone": 3,
          "pinyin_tone": "zhě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhè",
          "char": "这"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhe",
          "char": "着"
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "e"
        ],
        "auxiliary_chars": [
          "知",
          "鹅"
        ],
        "blend_method": "知鹅 → zhe"
      }
    },
    {
      "pinyin": "zhai",
      "initial": "zh",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhāi",
          "char": "摘"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǎi",
          "char": "窄"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhài",
          "char": "债"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "ai"
        ],
        "auxiliary_chars": [
          "知",
          "哀"
        ],
        "blend_method": "知哀 → zhai"
      }
    },
    {
      "pinyin": "zhao",
      "initial": "zh",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhāo",
          "char": "招"
        },
        {
          "tone": 2,
          "pinyin_tone": "zháo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǎo",
          "char": "找"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhào",
          "char": "照"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "ao"
        ],
        "auxiliary_chars": [
          "知",
          "熬"
        ],
        "blend_method": "知熬 → zhao"
      }
    },
    {
      "pinyin": "zhou",
      "initial": "zh",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhōu",
          "char": "周"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhòu",
          "char": "皱"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "ou"
        ],
        "auxiliary_chars": [
          "知",
          "欧"
        ],
        "blend_method": "知欧 → zhou"
      }
    },
    {
      "pinyin": "zhan",
      "initial": "zh",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhān",
          "char": "沾"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǎn",
          "char": "展"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhàn",
          "char": "站"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "an"
        ],
        "auxiliary_chars": [
          "知",
          "安"
        ],
        "blend_method": "知安 → zhan"
      }
    },
    {
      "pinyin": "zhen",
      "initial": "zh",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhēn",
          "char": "真"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhěn",
          "char": "枕"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhèn",
          "char": "阵"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "en"
        ],
        "auxiliary_chars": [
          "知",
          "恩"
        ],
        "blend_method": "知恩 → zhen"
      }
    },
    {
      "pinyin": "zhang",
      "initial": "zh",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhāng",
          "char": "张"
        },
        {
          "tone": 2,
          "pinyin_tone": "zháng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǎng",
          "char": "掌"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhàng",
          "char": "丈"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "ang"
        ],
        "auxiliary_chars": [
          "知",
          "昂"
        ],
        "blend_method": "知昂 → zhang"
      }
    },
    {
      "pinyin": "zheng",
      "initial": "zh",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhēng",
          "char": "争"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhéng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhěng",
          "char": "整"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhèng",
          "char": "正"
        },
        {
          "tone": 5,
          "pinyin_tone": "zheng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "eng"
        ],
        "auxiliary_chars": [
          "知",
          "鞥"
        ],
        "blend_method": "知鞥 → zheng"
      }
    },
    {
      "pinyin": "zhong",
      "initial": "zh",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhōng",
          "char": "中"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhóng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhòng",
          "char": "重"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "ong"
        ],
        "auxiliary_chars": [
          "知",
          "翁"
        ],
        "blend_method": "知翁 → zhong"
      }
    },
    {
      "pinyin": "zhu",
      "initial": "zh",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhū",
          "char": "猪"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhú",
          "char": "竹"
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǔ",
          "char": "主"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhù",
          "char": "住"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u"
        ],
        "auxiliary_chars": [
          "知",
          "乌"
        ],
        "blend_method": "知乌 → zhu"
      }
    },
    {
      "pinyin": "zhua",
      "initial": "zh",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuā",
          "char": "抓"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zhua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "啊"
        ],
        "blend_method": "知乌啊 → zhua"
      }
    },
    {
      "pinyin": "zhuo",
      "initial": "zh",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuō",
          "char": "桌"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zhuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "喔"
        ],
        "blend_method": "知乌喔 → zhuo"
      }
    },
    {
      "pinyin": "zhuai",
      "initial": "zh",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuài",
          "char": "拽"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhuai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "哀"
        ],
        "blend_method": "知乌哀 → zhuai"
      }
    },
    {
      "pinyin": "zhui",
      "initial": "zh",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuī",
          "char": "追"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuì",
          "char": "坠"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "衣"
        ],
        "blend_method": "知乌衣 → zhui"
      }
    },
    {
      "pinyin": "zhuan",
      "initial": "zh",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuān",
          "char": "专"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǎn",
          "char": "转"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuàn",
          "char": "赚"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "安"
        ],
        "blend_method": "知乌安 → zhuan"
      }
    },
    {
      "pinyin": "zhun",
      "initial": "zh",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zhún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhǔn",
          "char": "准"
        },
        {
          "tone": 4,
          "pinyin_tone": "zhùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zhun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "un"
        ],
        "auxiliary_chars": [
          "知",
          "温"
        ],
        "blend_method": "知温 → zhun"
      }
    },
    {
      "pinyin": "zhuang",
      "initial": "zh",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zhuāng",
          "char": "庄"
        },
        {
          "tone": 2,
          "pinyin_tone": "zhuáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zhuǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zhuàng",
          "char": "壮"
        },
        {
          "tone": 5,
          "pinyin_tone": "zhuang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "zh",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "知",
          "乌",
          "昂"
        ],
        "blend_method": "知乌昂 → zhuang"
      }
    },
    {
      "pinyin": "chi",
      "initial": "ch",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chī",
          "char": "吃"
        },
        {
          "tone": 2,
          "pinyin_tone": "chí",
          "char": "池"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǐ",
          "char": "尺"
        },
        {
          "tone": 4,
          "pinyin_tone": "chì",
          "char": "赤"
        },
        {
          "tone": 5,
          "pinyin_tone": "chi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "i"
        ],
        "auxiliary_chars": [
          "吃",
          "衣"
        ],
        "blend_method": "吃衣 → chi"
      }
    },
    {
      "pinyin": "cha",
      "initial": "ch",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chā",
          "char": "茶"
        },
        {
          "tone": 2,
          "pinyin_tone": "chá",
          "char": "查"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chà",
          "char": "岔"
        },
        {
          "tone": 5,
          "pinyin_tone": "cha",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "a"
        ],
        "auxiliary_chars": [
          "吃",
          "啊"
        ],
        "blend_method": "吃啊 → cha"
      }
    },
    {
      "pinyin": "che",
      "initial": "ch",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chē",
          "char": "车"
        },
        {
          "tone": 2,
          "pinyin_tone": "ché",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "chě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chè",
          "char": "彻"
        },
        {
          "tone": 5,
          "pinyin_tone": "che",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "e"
        ],
        "auxiliary_chars": [
          "吃",
          "鹅"
        ],
        "blend_method": "吃鹅 → che"
      }
    },
    {
      "pinyin": "chai",
      "initial": "ch",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "chái",
          "char": "柴"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chài",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "ai"
        ],
        "auxiliary_chars": [
          "吃",
          "哀"
        ],
        "blend_method": "吃哀 → chai"
      }
    },
    {
      "pinyin": "chao",
      "initial": "ch",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chāo",
          "char": "抄"
        },
        {
          "tone": 2,
          "pinyin_tone": "cháo",
          "char": "朝"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǎo",
          "char": "吵"
        },
        {
          "tone": 4,
          "pinyin_tone": "chào",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "ao"
        ],
        "auxiliary_chars": [
          "吃",
          "熬"
        ],
        "blend_method": "吃熬 → chao"
      }
    },
    {
      "pinyin": "chou",
      "initial": "ch",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chōu",
          "char": "抽"
        },
        {
          "tone": 2,
          "pinyin_tone": "chóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "chǒu",
          "char": "丑"
        },
        {
          "tone": 4,
          "pinyin_tone": "chòu",
          "char": "臭"
        },
        {
          "tone": 5,
          "pinyin_tone": "chou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "ou"
        ],
        "auxiliary_chars": [
          "吃",
          "欧"
        ],
        "blend_method": "吃欧 → chou"
      }
    },
    {
      "pinyin": "chan",
      "initial": "ch",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "chán",
          "char": "馋"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǎn",
          "char": "产"
        },
        {
          "tone": 4,
          "pinyin_tone": "chàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "an"
        ],
        "auxiliary_chars": [
          "吃",
          "安"
        ],
        "blend_method": "吃安 → chan"
      }
    },
    {
      "pinyin": "chen",
      "initial": "ch",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "chén",
          "char": "陈"
        },
        {
          "tone": 3,
          "pinyin_tone": "chěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chèn",
          "char": "衬"
        },
        {
          "tone": 5,
          "pinyin_tone": "chen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "en"
        ],
        "auxiliary_chars": [
          "吃",
          "恩"
        ],
        "blend_method": "吃恩 → chen"
      }
    },
    {
      "pinyin": "chang",
      "initial": "ch",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chāng",
          "char": "昌"
        },
        {
          "tone": 2,
          "pinyin_tone": "cháng",
          "char": "长"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǎng",
          "char": "场"
        },
        {
          "tone": 4,
          "pinyin_tone": "chàng",
          "char": "唱"
        },
        {
          "tone": 5,
          "pinyin_tone": "chang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "ang"
        ],
        "auxiliary_chars": [
          "吃",
          "昂"
        ],
        "blend_method": "吃昂 → chang"
      }
    },
    {
      "pinyin": "cheng",
      "initial": "ch",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chēng",
          "char": "撑"
        },
        {
          "tone": 2,
          "pinyin_tone": "chéng",
          "char": "成"
        },
        {
          "tone": 3,
          "pinyin_tone": "chěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chèng",
          "char": "称"
        },
        {
          "tone": 5,
          "pinyin_tone": "cheng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "eng"
        ],
        "auxiliary_chars": [
          "吃",
          "鞥"
        ],
        "blend_method": "吃鞥 → cheng"
      }
    },
    {
      "pinyin": "chong",
      "initial": "ch",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chōng",
          "char": "冲"
        },
        {
          "tone": 2,
          "pinyin_tone": "chóng",
          "char": "虫"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "ong"
        ],
        "auxiliary_chars": [
          "吃",
          "翁"
        ],
        "blend_method": "吃翁 → chong"
      }
    },
    {
      "pinyin": "chu",
      "initial": "ch",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chū",
          "char": "出"
        },
        {
          "tone": 2,
          "pinyin_tone": "chú",
          "char": "除"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǔ",
          "char": "楚"
        },
        {
          "tone": 4,
          "pinyin_tone": "chù",
          "char": "处"
        },
        {
          "tone": 5,
          "pinyin_tone": "chu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u"
        ],
        "auxiliary_chars": [
          "吃",
          "乌"
        ],
        "blend_method": "吃乌 → chu"
      }
    },
    {
      "pinyin": "chua",
      "initial": "ch",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuā",
          "char": "欻"
        },
        {
          "tone": 2,
          "pinyin_tone": "chuá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chuà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "啊"
        ],
        "blend_method": "吃乌啊 → chua"
      }
    },
    {
      "pinyin": "chuo",
      "initial": "ch",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "chuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chuò",
          "char": "绰"
        },
        {
          "tone": 5,
          "pinyin_tone": "chuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "喔"
        ],
        "blend_method": "吃乌喔 → chuo"
      }
    },
    {
      "pinyin": "chuai",
      "initial": "ch",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuāi",
          "char": "揣"
        },
        {
          "tone": 2,
          "pinyin_tone": "chuái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǎi",
          "char": "揣"
        },
        {
          "tone": 4,
          "pinyin_tone": "chuài",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chuai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "哀"
        ],
        "blend_method": "吃乌哀 → chuai"
      }
    },
    {
      "pinyin": "chui",
      "initial": "ch",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuī",
          "char": "吹"
        },
        {
          "tone": 2,
          "pinyin_tone": "chuí",
          "char": "垂"
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chuì",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "chui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "衣"
        ],
        "blend_method": "吃乌衣 → chui"
      }
    },
    {
      "pinyin": "chuan",
      "initial": "ch",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuān",
          "char": "穿"
        },
        {
          "tone": 2,
          "pinyin_tone": "chuán",
          "char": "传"
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǎn",
          "char": "船"
        },
        {
          "tone": 4,
          "pinyin_tone": "chuàn",
          "char": "串"
        },
        {
          "tone": 5,
          "pinyin_tone": "chuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "安"
        ],
        "blend_method": "吃乌安 → chuan"
      }
    },
    {
      "pinyin": "chun",
      "initial": "ch",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chūn",
          "char": "春"
        },
        {
          "tone": 2,
          "pinyin_tone": "chún",
          "char": "纯"
        },
        {
          "tone": 3,
          "pinyin_tone": "chǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "chùn",
          "char": "蠢"
        },
        {
          "tone": 5,
          "pinyin_tone": "chun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "un"
        ],
        "auxiliary_chars": [
          "吃",
          "温"
        ],
        "blend_method": "吃温 → chun"
      }
    },
    {
      "pinyin": "chuang",
      "initial": "ch",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "chuāng",
          "char": "窗"
        },
        {
          "tone": 2,
          "pinyin_tone": "chuáng",
          "char": "床"
        },
        {
          "tone": 3,
          "pinyin_tone": "chuǎng",
          "char": "闯"
        },
        {
          "tone": 4,
          "pinyin_tone": "chuàng",
          "char": "创"
        },
        {
          "tone": 5,
          "pinyin_tone": "chuang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "ch",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "吃",
          "乌",
          "昂"
        ],
        "blend_method": "吃乌昂 → chuang"
      }
    },
    {
      "pinyin": "shi",
      "initial": "sh",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shī",
          "char": "诗"
        },
        {
          "tone": 2,
          "pinyin_tone": "shí",
          "char": "十"
        },
        {
          "tone": 3,
          "pinyin_tone": "shǐ",
          "char": "使"
        },
        {
          "tone": 4,
          "pinyin_tone": "shì",
          "char": "是"
        },
        {
          "tone": 5,
          "pinyin_tone": "shi",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "i"
        ],
        "auxiliary_chars": [
          "诗",
          "衣"
        ],
        "blend_method": "诗衣 → shi"
      }
    },
    {
      "pinyin": "sha",
      "initial": "sh",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shā",
          "char": "沙"
        },
        {
          "tone": 2,
          "pinyin_tone": "shá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǎ",
          "char": "傻"
        },
        {
          "tone": 4,
          "pinyin_tone": "shà",
          "char": "厦"
        },
        {
          "tone": 5,
          "pinyin_tone": "sha",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "a"
        ],
        "auxiliary_chars": [
          "诗",
          "啊"
        ],
        "blend_method": "诗啊 → sha"
      }
    },
    {
      "pinyin": "she",
      "initial": "sh",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "shé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shè",
          "char": "射"
        },
        {
          "tone": 5,
          "pinyin_tone": "she",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "e"
        ],
        "auxiliary_chars": [
          "诗",
          "鹅"
        ],
        "blend_method": "诗鹅 → she"
      }
    },
    {
      "pinyin": "shei",
      "initial": "sh",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "shéi",
          "char": "谁"
        },
        {
          "tone": 3,
          "pinyin_tone": "shěi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shèi",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "shei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "ei"
        ],
        "auxiliary_chars": [
          "诗",
          "诶"
        ],
        "blend_method": "诗诶 → shei"
      }
    },
    {
      "pinyin": "shai",
      "initial": "sh",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "shái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shài",
          "char": "晒"
        },
        {
          "tone": 5,
          "pinyin_tone": "shai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "ai"
        ],
        "auxiliary_chars": [
          "诗",
          "哀"
        ],
        "blend_method": "诗哀 → shai"
      }
    },
    {
      "pinyin": "shao",
      "initial": "sh",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shāo",
          "char": "烧"
        },
        {
          "tone": 2,
          "pinyin_tone": "sháo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǎo",
          "char": "少"
        },
        {
          "tone": 4,
          "pinyin_tone": "shào",
          "char": "少"
        },
        {
          "tone": 5,
          "pinyin_tone": "shao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "ao"
        ],
        "auxiliary_chars": [
          "诗",
          "熬"
        ],
        "blend_method": "诗熬 → shao"
      }
    },
    {
      "pinyin": "shou",
      "initial": "sh",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shōu",
          "char": "收"
        },
        {
          "tone": 2,
          "pinyin_tone": "shóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǒu",
          "char": "手"
        },
        {
          "tone": 4,
          "pinyin_tone": "shòu",
          "char": "瘦"
        },
        {
          "tone": 5,
          "pinyin_tone": "shou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "ou"
        ],
        "auxiliary_chars": [
          "诗",
          "欧"
        ],
        "blend_method": "诗欧 → shou"
      }
    },
    {
      "pinyin": "shan",
      "initial": "sh",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shān",
          "char": "山"
        },
        {
          "tone": 2,
          "pinyin_tone": "shán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shàn",
          "char": "善"
        },
        {
          "tone": 5,
          "pinyin_tone": "shan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "an"
        ],
        "auxiliary_chars": [
          "诗",
          "安"
        ],
        "blend_method": "诗安 → shan"
      }
    },
    {
      "pinyin": "shen",
      "initial": "sh",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shēn",
          "char": "深"
        },
        {
          "tone": 2,
          "pinyin_tone": "shén",
          "char": "神"
        },
        {
          "tone": 3,
          "pinyin_tone": "shěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "shen",
          "char": "什"
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "en"
        ],
        "auxiliary_chars": [
          "诗",
          "恩"
        ],
        "blend_method": "诗恩 → shen"
      }
    },
    {
      "pinyin": "shang",
      "initial": "sh",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shāng",
          "char": "伤"
        },
        {
          "tone": 2,
          "pinyin_tone": "sháng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shàng",
          "char": "上"
        },
        {
          "tone": 5,
          "pinyin_tone": "shang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "ang"
        ],
        "auxiliary_chars": [
          "诗",
          "昂"
        ],
        "blend_method": "诗昂 → shang"
      }
    },
    {
      "pinyin": "sheng",
      "initial": "sh",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shēng",
          "char": "生"
        },
        {
          "tone": 2,
          "pinyin_tone": "shéng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shěng",
          "char": "省"
        },
        {
          "tone": 4,
          "pinyin_tone": "shèng",
          "char": "剩"
        },
        {
          "tone": 5,
          "pinyin_tone": "sheng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "eng"
        ],
        "auxiliary_chars": [
          "诗",
          "鞥"
        ],
        "blend_method": "诗鞥 → sheng"
      }
    },
    {
      "pinyin": "shu",
      "initial": "sh",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shū",
          "char": "书"
        },
        {
          "tone": 2,
          "pinyin_tone": "shú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shù",
          "char": "树"
        },
        {
          "tone": 5,
          "pinyin_tone": "shu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u"
        ],
        "auxiliary_chars": [
          "诗",
          "乌"
        ],
        "blend_method": "诗乌 → shu"
      }
    },
    {
      "pinyin": "shua",
      "initial": "sh",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuā",
          "char": "刷"
        },
        {
          "tone": 2,
          "pinyin_tone": "shuá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shuà",
          "char": "刷"
        },
        {
          "tone": 5,
          "pinyin_tone": "shua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "啊"
        ],
        "blend_method": "诗乌啊 → shua"
      }
    },
    {
      "pinyin": "shuo",
      "initial": "sh",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuō",
          "char": "说"
        },
        {
          "tone": 2,
          "pinyin_tone": "shuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shuò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "shuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "喔"
        ],
        "blend_method": "诗乌喔 → shuo"
      }
    },
    {
      "pinyin": "shuai",
      "initial": "sh",
      "final": "uai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuāi",
          "char": "摔"
        },
        {
          "tone": 2,
          "pinyin_tone": "shuái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shuài",
          "char": "帅"
        },
        {
          "tone": 5,
          "pinyin_tone": "shuai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "ai"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "哀"
        ],
        "blend_method": "诗乌哀 → shuai"
      }
    },
    {
      "pinyin": "shui",
      "initial": "sh",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "shuí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǐ",
          "char": "水"
        },
        {
          "tone": 4,
          "pinyin_tone": "shuì",
          "char": "睡"
        },
        {
          "tone": 5,
          "pinyin_tone": "shui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "衣"
        ],
        "blend_method": "诗乌衣 → shui"
      }
    },
    {
      "pinyin": "shuan",
      "initial": "sh",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuān",
          "char": "栓"
        },
        {
          "tone": 2,
          "pinyin_tone": "shuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shuàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "shuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "安"
        ],
        "blend_method": "诗乌安 → shuan"
      }
    },
    {
      "pinyin": "shun",
      "initial": "sh",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "shún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "shùn",
          "char": "顺"
        },
        {
          "tone": 5,
          "pinyin_tone": "shun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "un"
        ],
        "auxiliary_chars": [
          "诗",
          "温"
        ],
        "blend_method": "诗温 → shun"
      }
    },
    {
      "pinyin": "shuang",
      "initial": "sh",
      "final": "uang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "shuāng",
          "char": "双"
        },
        {
          "tone": 2,
          "pinyin_tone": "shuáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "shuǎng",
          "char": "爽"
        },
        {
          "tone": 4,
          "pinyin_tone": "shuàng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "shuang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "sh",
          "u",
          "ang"
        ],
        "auxiliary_chars": [
          "诗",
          "乌",
          "昂"
        ],
        "blend_method": "诗乌昂 → shuang"
      }
    },
    {
      "pinyin": "ri",
      "initial": "r",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "rí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "rǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rì",
          "char": "日"
        },
        {
          "tone": 5,
          "pinyin_tone": "ri",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "i"
        ],
        "auxiliary_chars": [
          "日",
          "衣"
        ],
        "blend_method": "日衣 → ri"
      }
    },
    {
      "pinyin": "re",
      "initial": "r",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ré",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "rě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rè",
          "char": "热"
        },
        {
          "tone": 5,
          "pinyin_tone": "re",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "e"
        ],
        "auxiliary_chars": [
          "日",
          "鹅"
        ],
        "blend_method": "日鹅 → re"
      }
    },
    {
      "pinyin": "rao",
      "initial": "r",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ráo",
          "char": "饶"
        },
        {
          "tone": 3,
          "pinyin_tone": "rǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rào",
          "char": "绕"
        },
        {
          "tone": 5,
          "pinyin_tone": "rao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "ao"
        ],
        "auxiliary_chars": [
          "日",
          "熬"
        ],
        "blend_method": "日熬 → rao"
      }
    },
    {
      "pinyin": "rou",
      "initial": "r",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "róu",
          "char": "柔"
        },
        {
          "tone": 3,
          "pinyin_tone": "rǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "ròu",
          "char": "肉"
        },
        {
          "tone": 5,
          "pinyin_tone": "rou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "ou"
        ],
        "auxiliary_chars": [
          "日",
          "欧"
        ],
        "blend_method": "日欧 → rou"
      }
    },
    {
      "pinyin": "ran",
      "initial": "r",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "rán",
          "char": "然"
        },
        {
          "tone": 3,
          "pinyin_tone": "rǎn",
          "char": "染"
        },
        {
          "tone": 4,
          "pinyin_tone": "ràn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ran",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "an"
        ],
        "auxiliary_chars": [
          "日",
          "安"
        ],
        "blend_method": "日安 → ran"
      }
    },
    {
      "pinyin": "ren",
      "initial": "r",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "rén",
          "char": "人"
        },
        {
          "tone": 3,
          "pinyin_tone": "rěn",
          "char": "忍"
        },
        {
          "tone": 4,
          "pinyin_tone": "rèn",
          "char": "认"
        },
        {
          "tone": 5,
          "pinyin_tone": "ren",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "en"
        ],
        "auxiliary_chars": [
          "日",
          "恩"
        ],
        "blend_method": "日恩 → ren"
      }
    },
    {
      "pinyin": "rang",
      "initial": "r",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rāng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ráng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "rǎng",
          "char": "嚷"
        },
        {
          "tone": 4,
          "pinyin_tone": "ràng",
          "char": "让"
        },
        {
          "tone": 5,
          "pinyin_tone": "rang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "ang"
        ],
        "auxiliary_chars": [
          "日",
          "昂"
        ],
        "blend_method": "日昂 → rang"
      }
    },
    {
      "pinyin": "reng",
      "initial": "r",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "réng",
          "char": "仍"
        },
        {
          "tone": 3,
          "pinyin_tone": "rěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "reng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "eng"
        ],
        "auxiliary_chars": [
          "日",
          "鞥"
        ],
        "blend_method": "日鞥 → reng"
      }
    },
    {
      "pinyin": "rong",
      "initial": "r",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rōng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "róng",
          "char": "容"
        },
        {
          "tone": 3,
          "pinyin_tone": "rǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "ròng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "rong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "ong"
        ],
        "auxiliary_chars": [
          "日",
          "翁"
        ],
        "blend_method": "日翁 → rong"
      }
    },
    {
      "pinyin": "ru",
      "initial": "r",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "rú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "rǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rù",
          "char": "入"
        },
        {
          "tone": 5,
          "pinyin_tone": "ru",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "u"
        ],
        "auxiliary_chars": [
          "日",
          "乌"
        ],
        "blend_method": "日乌 → ru"
      }
    },
    {
      "pinyin": "rua",
      "initial": "r",
      "final": "ua",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ruā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ruá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ruǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "ruà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "rua",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "u",
          "a"
        ],
        "auxiliary_chars": [
          "日",
          "乌",
          "啊"
        ],
        "blend_method": "日乌啊 → rua"
      }
    },
    {
      "pinyin": "ruo",
      "initial": "r",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ruō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ruó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ruǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "ruò",
          "char": "弱"
        },
        {
          "tone": 5,
          "pinyin_tone": "ruo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "日",
          "乌",
          "喔"
        ],
        "blend_method": "日乌喔 → ruo"
      }
    },
    {
      "pinyin": "rui",
      "initial": "r",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ruī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ruí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ruǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "ruì",
          "char": "锐"
        },
        {
          "tone": 5,
          "pinyin_tone": "rui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "日",
          "乌",
          "衣"
        ],
        "blend_method": "日乌衣 → rui"
      }
    },
    {
      "pinyin": "ruan",
      "initial": "r",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "ruān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "ruán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "ruǎn",
          "char": "软"
        },
        {
          "tone": 4,
          "pinyin_tone": "ruàn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ruan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "日",
          "乌",
          "安"
        ],
        "blend_method": "日乌安 → ruan"
      }
    },
    {
      "pinyin": "run",
      "initial": "r",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "rūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "rún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "rǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "rùn",
          "char": "润"
        },
        {
          "tone": 5,
          "pinyin_tone": "run",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "r",
          "un"
        ],
        "auxiliary_chars": [
          "日",
          "温"
        ],
        "blend_method": "日温 → run"
      }
    },
    {
      "pinyin": "zi",
      "initial": "z",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zī",
          "char": "资"
        },
        {
          "tone": 2,
          "pinyin_tone": "zí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǐ",
          "char": "子"
        },
        {
          "tone": 4,
          "pinyin_tone": "zì",
          "char": "字"
        },
        {
          "tone": 5,
          "pinyin_tone": "zi",
          "char": "子"
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "i"
        ],
        "auxiliary_chars": [
          "资",
          "衣"
        ],
        "blend_method": "资衣 → zi"
      }
    },
    {
      "pinyin": "za",
      "initial": "z",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zá",
          "char": "杂"
        },
        {
          "tone": 3,
          "pinyin_tone": "zǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "za",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "a"
        ],
        "auxiliary_chars": [
          "资",
          "啊"
        ],
        "blend_method": "资啊 → za"
      }
    },
    {
      "pinyin": "ze",
      "initial": "z",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zé",
          "char": "则"
        },
        {
          "tone": 3,
          "pinyin_tone": "zě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zè",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "ze",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "e"
        ],
        "auxiliary_chars": [
          "资",
          "鹅"
        ],
        "blend_method": "资鹅 → ze"
      }
    },
    {
      "pinyin": "zai",
      "initial": "z",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zāi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǎi",
          "char": "宰"
        },
        {
          "tone": 4,
          "pinyin_tone": "zài",
          "char": "在"
        },
        {
          "tone": 5,
          "pinyin_tone": "zai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ai"
        ],
        "auxiliary_chars": [
          "资",
          "哀"
        ],
        "blend_method": "资哀 → zai"
      }
    },
    {
      "pinyin": "zei",
      "initial": "z",
      "final": "ei",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zēi",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zéi",
          "char": "贼"
        },
        {
          "tone": 3,
          "pinyin_tone": "zěi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zèi",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zei",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ei"
        ],
        "auxiliary_chars": [
          "资",
          "诶"
        ],
        "blend_method": "资诶 → zei"
      }
    },
    {
      "pinyin": "zao",
      "initial": "z",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "záo",
          "char": "早"
        },
        {
          "tone": 3,
          "pinyin_tone": "zǎo",
          "char": "早"
        },
        {
          "tone": 4,
          "pinyin_tone": "zào",
          "char": "造"
        },
        {
          "tone": 5,
          "pinyin_tone": "zao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ao"
        ],
        "auxiliary_chars": [
          "资",
          "熬"
        ],
        "blend_method": "资熬 → zao"
      }
    },
    {
      "pinyin": "zou",
      "initial": "z",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǒu",
          "char": "走"
        },
        {
          "tone": 4,
          "pinyin_tone": "zòu",
          "char": "奏"
        },
        {
          "tone": 5,
          "pinyin_tone": "zou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ou"
        ],
        "auxiliary_chars": [
          "资",
          "欧"
        ],
        "blend_method": "资欧 → zou"
      }
    },
    {
      "pinyin": "zan",
      "initial": "z",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǎn",
          "char": "咱"
        },
        {
          "tone": 4,
          "pinyin_tone": "zàn",
          "char": "赞"
        },
        {
          "tone": 5,
          "pinyin_tone": "zan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "an"
        ],
        "auxiliary_chars": [
          "资",
          "安"
        ],
        "blend_method": "资安 → zan"
      }
    },
    {
      "pinyin": "zen",
      "initial": "z",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zěn",
          "char": "怎"
        },
        {
          "tone": 4,
          "pinyin_tone": "zèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "en"
        ],
        "auxiliary_chars": [
          "资",
          "恩"
        ],
        "blend_method": "资恩 → zen"
      }
    },
    {
      "pinyin": "zang",
      "initial": "z",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zāng",
          "char": "脏"
        },
        {
          "tone": 2,
          "pinyin_tone": "záng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǎng",
          "char": "脏"
        },
        {
          "tone": 4,
          "pinyin_tone": "zàng",
          "char": "葬"
        },
        {
          "tone": 5,
          "pinyin_tone": "zang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ang"
        ],
        "auxiliary_chars": [
          "资",
          "昂"
        ],
        "blend_method": "资昂 → zang"
      }
    },
    {
      "pinyin": "zeng",
      "initial": "z",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zéng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zèng",
          "char": "赠"
        },
        {
          "tone": 5,
          "pinyin_tone": "zeng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "eng"
        ],
        "auxiliary_chars": [
          "资",
          "鞥"
        ],
        "blend_method": "资鞥 → zeng"
      }
    },
    {
      "pinyin": "zong",
      "initial": "z",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zōng",
          "char": "宗"
        },
        {
          "tone": 2,
          "pinyin_tone": "zóng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǒng",
          "char": "总"
        },
        {
          "tone": 4,
          "pinyin_tone": "zòng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "ong"
        ],
        "auxiliary_chars": [
          "资",
          "翁"
        ],
        "blend_method": "资翁 → zong"
      }
    },
    {
      "pinyin": "zu",
      "initial": "z",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǔ",
          "char": "祖"
        },
        {
          "tone": 4,
          "pinyin_tone": "zù",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "u"
        ],
        "auxiliary_chars": [
          "资",
          "乌"
        ],
        "blend_method": "资乌 → zu"
      }
    },
    {
      "pinyin": "zuo",
      "initial": "z",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zuō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zuò",
          "char": "做"
        },
        {
          "tone": 5,
          "pinyin_tone": "zuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "资",
          "乌",
          "喔"
        ],
        "blend_method": "资乌喔 → zuo"
      }
    },
    {
      "pinyin": "zui",
      "initial": "z",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zuī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "zuí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zuǐ",
          "char": "嘴"
        },
        {
          "tone": 4,
          "pinyin_tone": "zuì",
          "char": "最"
        },
        {
          "tone": 5,
          "pinyin_tone": "zui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "资",
          "乌",
          "衣"
        ],
        "blend_method": "资乌衣 → zui"
      }
    },
    {
      "pinyin": "zuan",
      "initial": "z",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zuān",
          "char": "钻"
        },
        {
          "tone": 2,
          "pinyin_tone": "zuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zuǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zuàn",
          "char": "钻"
        },
        {
          "tone": 5,
          "pinyin_tone": "zuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "资",
          "乌",
          "安"
        ],
        "blend_method": "资乌安 → zuan"
      }
    },
    {
      "pinyin": "zun",
      "initial": "z",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "zūn",
          "char": "尊"
        },
        {
          "tone": 2,
          "pinyin_tone": "zún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "zǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "zùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "zun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "z",
          "un"
        ],
        "auxiliary_chars": [
          "资",
          "温"
        ],
        "blend_method": "资温 → zun"
      }
    },
    {
      "pinyin": "ci",
      "initial": "c",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cí",
          "char": "词"
        },
        {
          "tone": 3,
          "pinyin_tone": "cǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cì",
          "char": "次"
        },
        {
          "tone": 5,
          "pinyin_tone": "ci",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "i"
        ],
        "auxiliary_chars": [
          "次",
          "衣"
        ],
        "blend_method": "次衣 → ci"
      }
    },
    {
      "pinyin": "ca",
      "initial": "c",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cǎ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cà",
          "char": "擦"
        },
        {
          "tone": 5,
          "pinyin_tone": "ca",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "a"
        ],
        "auxiliary_chars": [
          "次",
          "啊"
        ],
        "blend_method": "次啊 → ca"
      }
    },
    {
      "pinyin": "ce",
      "initial": "c",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cè",
          "char": "策"
        },
        {
          "tone": 5,
          "pinyin_tone": "ce",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "e"
        ],
        "auxiliary_chars": [
          "次",
          "鹅"
        ],
        "blend_method": "次鹅 → ce"
      }
    },
    {
      "pinyin": "cai",
      "initial": "c",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cāi",
          "char": "猜"
        },
        {
          "tone": 2,
          "pinyin_tone": "cái",
          "char": "才"
        },
        {
          "tone": 3,
          "pinyin_tone": "cǎi",
          "char": "彩"
        },
        {
          "tone": 4,
          "pinyin_tone": "cài",
          "char": "菜"
        },
        {
          "tone": 5,
          "pinyin_tone": "cai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "ai"
        ],
        "auxiliary_chars": [
          "次",
          "哀"
        ],
        "blend_method": "次哀 → cai"
      }
    },
    {
      "pinyin": "cao",
      "initial": "c",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cāo",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cáo",
          "char": "曹"
        },
        {
          "tone": 3,
          "pinyin_tone": "cǎo",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cào",
          "char": "草"
        },
        {
          "tone": 5,
          "pinyin_tone": "cao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "ao"
        ],
        "auxiliary_chars": [
          "次",
          "熬"
        ],
        "blend_method": "次熬 → cao"
      }
    },
    {
      "pinyin": "cou",
      "initial": "c",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cōu",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "còu",
          "char": "凑"
        },
        {
          "tone": 5,
          "pinyin_tone": "cou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "ou"
        ],
        "auxiliary_chars": [
          "次",
          "欧"
        ],
        "blend_method": "次欧 → cou"
      }
    },
    {
      "pinyin": "can",
      "initial": "c",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cān",
          "char": "参"
        },
        {
          "tone": 2,
          "pinyin_tone": "cán",
          "char": "残"
        },
        {
          "tone": 3,
          "pinyin_tone": "cǎn",
          "char": "惨"
        },
        {
          "tone": 4,
          "pinyin_tone": "càn",
          "char": "灿"
        },
        {
          "tone": 5,
          "pinyin_tone": "can",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "an"
        ],
        "auxiliary_chars": [
          "次",
          "安"
        ],
        "blend_method": "次安 → can"
      }
    },
    {
      "pinyin": "cen",
      "initial": "c",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cēn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cén",
          "char": "岑"
        },
        {
          "tone": 3,
          "pinyin_tone": "cěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "cen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "en"
        ],
        "auxiliary_chars": [
          "次",
          "恩"
        ],
        "blend_method": "次恩 → cen"
      }
    },
    {
      "pinyin": "cang",
      "initial": "c",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cāng",
          "char": "仓"
        },
        {
          "tone": 2,
          "pinyin_tone": "cáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cǎng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "càng",
          "char": "藏"
        },
        {
          "tone": 5,
          "pinyin_tone": "cang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "ang"
        ],
        "auxiliary_chars": [
          "次",
          "昂"
        ],
        "blend_method": "次昂 → cang"
      }
    },
    {
      "pinyin": "ceng",
      "initial": "c",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cēng",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "céng",
          "char": "层"
        },
        {
          "tone": 3,
          "pinyin_tone": "cěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cèng",
          "char": "蹭"
        },
        {
          "tone": 5,
          "pinyin_tone": "ceng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "eng"
        ],
        "auxiliary_chars": [
          "次",
          "鞥"
        ],
        "blend_method": "次鞥 → ceng"
      }
    },
    {
      "pinyin": "cong",
      "initial": "c",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cōng",
          "char": "聪"
        },
        {
          "tone": 2,
          "pinyin_tone": "cóng",
          "char": "从"
        },
        {
          "tone": 3,
          "pinyin_tone": "cǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "còng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "cong",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "ong"
        ],
        "auxiliary_chars": [
          "次",
          "翁"
        ],
        "blend_method": "次翁 → cong"
      }
    },
    {
      "pinyin": "cu",
      "initial": "c",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cù",
          "char": "醋"
        },
        {
          "tone": 5,
          "pinyin_tone": "cu",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "u"
        ],
        "auxiliary_chars": [
          "次",
          "乌"
        ],
        "blend_method": "次乌 → cu"
      }
    },
    {
      "pinyin": "cuo",
      "initial": "c",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cuō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cuó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cuǒ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cuò",
          "char": "错"
        },
        {
          "tone": 5,
          "pinyin_tone": "cuo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "次",
          "乌",
          "喔"
        ],
        "blend_method": "次乌喔 → cuo"
      }
    },
    {
      "pinyin": "cui",
      "initial": "c",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cuī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cuí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cuǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cuì",
          "char": "脆"
        },
        {
          "tone": 5,
          "pinyin_tone": "cui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "次",
          "乌",
          "衣"
        ],
        "blend_method": "次乌衣 → cui"
      }
    },
    {
      "pinyin": "cuan",
      "initial": "c",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cuān",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "cuán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cuǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cuàn",
          "char": "窜"
        },
        {
          "tone": 5,
          "pinyin_tone": "cuan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "次",
          "乌",
          "安"
        ],
        "blend_method": "次乌安 → cuan"
      }
    },
    {
      "pinyin": "cun",
      "initial": "c",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "cūn",
          "char": "村"
        },
        {
          "tone": 2,
          "pinyin_tone": "cún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "cǔn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "cùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "cun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "c",
          "un"
        ],
        "auxiliary_chars": [
          "次",
          "温"
        ],
        "blend_method": "次温 → cun"
      }
    },
    {
      "pinyin": "si",
      "initial": "s",
      "final": "i",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sī",
          "char": "思"
        },
        {
          "tone": 2,
          "pinyin_tone": "sí",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǐ",
          "char": "死"
        },
        {
          "tone": 4,
          "pinyin_tone": "sì",
          "char": "四"
        },
        {
          "tone": 5,
          "pinyin_tone": "si",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "i"
        ],
        "auxiliary_chars": [
          "思",
          "衣"
        ],
        "blend_method": "思衣 → si"
      }
    },
    {
      "pinyin": "sa",
      "initial": "s",
      "final": "a",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sā",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "sá",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǎ",
          "char": "洒"
        },
        {
          "tone": 4,
          "pinyin_tone": "sà",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "sa",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "a"
        ],
        "auxiliary_chars": [
          "思",
          "啊"
        ],
        "blend_method": "思啊 → sa"
      }
    },
    {
      "pinyin": "se",
      "initial": "s",
      "final": "e",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sē",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "sé",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sě",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sè",
          "char": "色"
        },
        {
          "tone": 5,
          "pinyin_tone": "se",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "e"
        ],
        "auxiliary_chars": [
          "思",
          "鹅"
        ],
        "blend_method": "思鹅 → se"
      }
    },
    {
      "pinyin": "sai",
      "initial": "s",
      "final": "ai",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sāi",
          "char": "腮"
        },
        {
          "tone": 2,
          "pinyin_tone": "sái",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǎi",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sài",
          "char": "赛"
        },
        {
          "tone": 5,
          "pinyin_tone": "sai",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "ai"
        ],
        "auxiliary_chars": [
          "思",
          "哀"
        ],
        "blend_method": "思哀 → sai"
      }
    },
    {
      "pinyin": "sao",
      "initial": "s",
      "final": "ao",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sāo",
          "char": "骚"
        },
        {
          "tone": 2,
          "pinyin_tone": "sáo",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǎo",
          "char": "扫"
        },
        {
          "tone": 4,
          "pinyin_tone": "sào",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "sao",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "ao"
        ],
        "auxiliary_chars": [
          "思",
          "熬"
        ],
        "blend_method": "思熬 → sao"
      }
    },
    {
      "pinyin": "sou",
      "initial": "s",
      "final": "ou",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sōu",
          "char": "搜"
        },
        {
          "tone": 2,
          "pinyin_tone": "sóu",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǒu",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sòu",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "sou",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "ou"
        ],
        "auxiliary_chars": [
          "思",
          "欧"
        ],
        "blend_method": "思欧 → sou"
      }
    },
    {
      "pinyin": "san",
      "initial": "s",
      "final": "an",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sān",
          "char": "三"
        },
        {
          "tone": 2,
          "pinyin_tone": "sán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǎn",
          "char": "散"
        },
        {
          "tone": 4,
          "pinyin_tone": "sàn",
          "char": "散"
        },
        {
          "tone": 5,
          "pinyin_tone": "san",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "an"
        ],
        "auxiliary_chars": [
          "思",
          "安"
        ],
        "blend_method": "思安 → san"
      }
    },
    {
      "pinyin": "sen",
      "initial": "s",
      "final": "en",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sēn",
          "char": "森"
        },
        {
          "tone": 2,
          "pinyin_tone": "sén",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sěn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sèn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "sen",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "en"
        ],
        "auxiliary_chars": [
          "思",
          "恩"
        ],
        "blend_method": "思恩 → sen"
      }
    },
    {
      "pinyin": "sang",
      "initial": "s",
      "final": "ang",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sāng",
          "char": "桑"
        },
        {
          "tone": 2,
          "pinyin_tone": "sáng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǎng",
          "char": "嗓"
        },
        {
          "tone": 4,
          "pinyin_tone": "sàng",
          "char": "丧"
        },
        {
          "tone": 5,
          "pinyin_tone": "sang",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "ang"
        ],
        "auxiliary_chars": [
          "思",
          "昂"
        ],
        "blend_method": "思昂 → sang"
      }
    },
    {
      "pinyin": "seng",
      "initial": "s",
      "final": "eng",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sēng",
          "char": "僧"
        },
        {
          "tone": 2,
          "pinyin_tone": "séng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sěng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sèng",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "seng",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "eng"
        ],
        "auxiliary_chars": [
          "思",
          "鞥"
        ],
        "blend_method": "思鞥 → seng"
      }
    },
    {
      "pinyin": "song",
      "initial": "s",
      "final": "ong",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sōng",
          "char": "松"
        },
        {
          "tone": 2,
          "pinyin_tone": "sóng",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǒng",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sòng",
          "char": "送"
        },
        {
          "tone": 5,
          "pinyin_tone": "song",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "ong"
        ],
        "auxiliary_chars": [
          "思",
          "翁"
        ],
        "blend_method": "思翁 → song"
      }
    },
    {
      "pinyin": "su",
      "initial": "s",
      "final": "u",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sū",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "sú",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǔ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "sù",
          "char": "素"
        },
        {
          "tone": 5,
          "pinyin_tone": "su",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "u"
        ],
        "auxiliary_chars": [
          "思",
          "乌"
        ],
        "blend_method": "思乌 → su"
      }
    },
    {
      "pinyin": "suo",
      "initial": "s",
      "final": "uo",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "suō",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "suó",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "suǒ",
          "char": "所"
        },
        {
          "tone": 4,
          "pinyin_tone": "suò",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "suo",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "u",
          "o"
        ],
        "auxiliary_chars": [
          "思",
          "乌",
          "喔"
        ],
        "blend_method": "思乌喔 → suo"
      }
    },
    {
      "pinyin": "sui",
      "initial": "s",
      "final": "ui",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "suī",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "suí",
          "char": "随"
        },
        {
          "tone": 3,
          "pinyin_tone": "suǐ",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "suì",
          "char": "碎"
        },
        {
          "tone": 5,
          "pinyin_tone": "sui",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "u",
          "i"
        ],
        "auxiliary_chars": [
          "思",
          "乌",
          "衣"
        ],
        "blend_method": "思乌衣 → sui"
      }
    },
    {
      "pinyin": "suan",
      "initial": "s",
      "final": "uan",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "suān",
          "char": "酸"
        },
        {
          "tone": 2,
          "pinyin_tone": "suán",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "suǎn",
          "char": null
        },
        {
          "tone": 4,
          "pinyin_tone": "suàn",
          "char": "算"
        },
        {
          "tone": 5,
          "pinyin_tone": "suan",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "u",
          "an"
        ],
        "auxiliary_chars": [
          "思",
          "乌",
          "安"
        ],
        "blend_method": "思乌安 → suan"
      }
    },
    {
      "pinyin": "sun",
      "initial": "s",
      "final": "un",
      "tones": [
        {
          "tone": 1,
          "pinyin_tone": "sūn",
          "char": null
        },
        {
          "tone": 2,
          "pinyin_tone": "sún",
          "char": null
        },
        {
          "tone": 3,
          "pinyin_tone": "sǔn",
          "char": "损"
        },
        {
          "tone": 4,
          "pinyin_tone": "sùn",
          "char": null
        },
        {
          "tone": 5,
          "pinyin_tone": "sun",
          "char": null
        }
      ],
      "decomposition": {
        "parts": [
          "s",
          "un"
        ],
        "auxiliary_chars": [
          "思",
          "温"
        ],
        "blend_method": "思温 → sun"
      }
    }
  ]
}
```
