#!/usr/bin/env python3
"""Generate the complete pinyin-meta.md file with all valid pinyin syllables."""

import json

# All valid pinyin syllables organized by initial, with tone-character mappings
# Format: {pinyin: {tone: char, ...}}
# None means no common character exists for that tone

SYLLABLE_DATA = {
    # === 零声母 (Zero initial) ===
    "a": {1: "阿", 2: "啊", 3: "啊", 4: "啊", 5: "啊"},
    "o": {1: "噢", 2: "哦", 3: "哦", 4: "哦", 5: "哦"},
    "e": {1: "鹅", 2: "额", 3: "恶", 4: "饿", 5: None},
    "ai": {1: "哀", 2: "挨", 3: "矮", 4: "爱", 5: None},
    "ei": {1: "诶", 2: "诶", 3: "诶", 4: "诶", 5: None},
    "ao": {1: "熬", 2: "熬", 3: "袄", 4: "奥", 5: None},
    "ou": {1: "欧", 2: "偶", 3: "偶", 4: "呕", 5: None},
    "an": {1: "安", 2: "安", 3: "俺", 4: "暗", 5: None},
    "en": {1: "恩", 2: None, 3: None, 4: "摁", 5: None},
    "ang": {1: "肮", 2: "昂", 3: None, 4: "盎", 5: None},
    "eng": {1: "鞥", 2: None, 3: None, 4: None, 5: None},
    "er": {1: None, 2: "儿", 3: "耳", 4: "二", 5: None},

    # === y 系列 ===
    "yi": {1: "一", 2: "移", 3: "以", 4: "义", 5: None},
    "ya": {1: "鸭", 2: "牙", 3: "哑", 4: "亚", 5: "呀"},
    "yo": {1: "哟", 2: None, 3: None, 4: None, 5: "哟"},
    "ye": {1: "耶", 2: "爷", 3: "也", 4: "叶", 5: None},
    "yao": {1: "腰", 2: "摇", 3: "咬", 4: "要", 5: None},
    "you": {1: "优", 2: "由", 3: "有", 4: "又", 5: None},
    "yan": {1: "烟", 2: "言", 3: "眼", 4: "燕", 5: None},
    "yin": {1: "音", 2: "银", 3: "引", 4: "印", 5: None},
    "yang": {1: "央", 2: "阳", 3: "养", 4: "样", 5: None},
    "ying": {1: "鹰", 2: "营", 3: "影", 4: "硬", 5: None},
    "yong": {1: "拥", 2: "永", 3: "勇", 4: "用", 5: None},
    "yu": {1: "迂", 2: "鱼", 3: "雨", 4: "玉", 5: None},
    "yue": {1: "约", 2: "月", 3: None, 4: "越", 5: None},
    "yuan": {1: "冤", 2: "圆", 3: "远", 4: "院", 5: None},
    "yun": {1: "晕", 2: "云", 3: "允", 4: "运", 5: None},

    # === w 系列 ===
    "wu": {1: "乌", 2: "无", 3: "五", 4: "物", 5: None},
    "wa": {1: "蛙", 2: "娃", 3: "瓦", 4: "袜", 5: "哇"},
    "wo": {1: "窝", 2: None, 3: "我", 4: "卧", 5: None},
    "wai": {1: "歪", 2: None, 3: None, 4: "外", 5: None},
    "wei": {1: "威", 2: "为", 3: "伟", 4: "位", 5: None},
    "wan": {1: "弯", 2: "完", 3: "晚", 4: "万", 5: None},
    "wen": {1: "温", 2: "文", 3: "稳", 4: "问", 5: None},
    "wang": {1: "汪", 2: "王", 3: "往", 4: "望", 5: None},
    "weng": {1: "翁", 2: None, 3: "蕹", 4: "瓮", 5: None},

    # === b 系列 ===
    "ba": {1: "八", 2: "拔", 3: "把", 4: "爸", 5: "吧"},
    "bo": {1: "波", 2: "博", 3: "簸", 4: "柏", 5: None},
    "bai": {1: "掰", 2: "白", 3: "百", 4: "败", 5: None},
    "bei": {1: "杯", 2: None, 3: "北", 4: "被", 5: None},
    "bao": {1: "包", 2: "薄", 3: "宝", 4: "报", 5: None},
    "ban": {1: "班", 2: None, 3: "板", 4: "半", 5: None},
    "ben": {1: "奔", 2: None, 3: "本", 4: "笨", 5: None},
    "bang": {1: "帮", 2: "膀", 3: "绑", 4: "棒", 5: None},
    "beng": {1: "崩", 2: "甭", 3: "绷", 4: "蹦", 5: None},
    "bi": {1: "逼", 2: "鼻", 3: "比", 4: "必", 5: None},
    "bie": {1: "鳖", 2: "别", 3: "瘪", 4: None, 5: None},
    "biao": {1: "标", 2: None, 3: "表", 4: None, 5: None},
    "bian": {1: "边", 2: None, 3: "扁", 4: "变", 5: None},
    "bin": {1: "宾", 2: None, 3: None, 4: "鬓", 5: None},
    "bing": {1: "冰", 2: None, 3: "饼", 4: "病", 5: None},
    "bu": {1: None, 2: "不", 3: "补", 4: "步", 5: "不"},

    # === p 系列 ===
    "pa": {1: "趴", 2: "爬", 3: None, 4: "怕", 5: "啪"},
    "po": {1: "坡", 2: "婆", 3: None, 4: "破", 5: None},
    "pai": {1: "拍", 2: "排", 3: None, 4: "派", 5: None},
    "pei": {1: "胚", 2: "陪", 3: None, 4: "配", 5: None},
    "pao": {1: "抛", 2: "袍", 3: "跑", 4: "炮", 5: None},
    "pou": {1: "剖", 2: None, 3: None, 4: None, 5: None},
    "pan": {1: "攀", 2: "盘", 3: None, 4: "判", 5: None},
    "pen": {1: "喷", 2: "盆", 3: None, 4: "喷", 5: None},
    "pang": {1: "乓", 2: "旁", 3: None, 4: "胖", 5: None},
    "peng": {1: "烹", 2: "朋", 3: "捧", 4: "碰", 5: None},
    "pi": {1: "批", 2: "皮", 3: "匹", 4: "屁", 5: None},
    "pie": {1: "撇", 2: None, 3: "撇", 4: None, 5: None},
    "piao": {1: "飘", 2: "瓢", 3: None, 4: "票", 5: None},
    "pian": {1: "偏", 2: "便", 3: None, 4: "片", 5: None},
    "pin": {1: "拼", 2: "贫", 3: "品", 4: "聘", 5: None},
    "ping": {1: "乒", 2: "平", 3: None, 4: None, 5: None},
    "pu": {1: "扑", 2: "仆", 3: "普", 4: "铺", 5: None},

    # === m 系列 ===
    "ma": {1: "妈", 2: "麻", 3: "马", 4: "骂", 5: "吗"},
    "mo": {1: "摸", 2: "模", 3: "抹", 4: "末", 5: "么"},
    "me": {1: None, 2: None, 3: None, 4: None, 5: "么"},
    "mai": {1: "埋", 2: "埋", 3: "买", 4: "卖", 5: None},
    "mei": {1: None, 2: "没", 3: "美", 4: "妹", 5: None},
    "mao": {1: "猫", 2: "毛", 3: "卯", 4: "帽", 5: None},
    "mou": {1: "哞", 2: "谋", 3: "某", 4: None, 5: None},
    "man": {1: None, 2: "瞒", 3: "满", 4: "慢", 5: None},
    "men": {1: "闷", 2: "门", 3: None, 4: "闷", 5: "们"},
    "mang": {1: None, 2: "忙", 3: "莽", 4: None, 5: None},
    "meng": {1: "蒙", 2: "蒙", 3: "猛", 4: "梦", 5: None},
    "mi": {1: "咪", 2: "迷", 3: "米", 4: "密", 5: None},
    "mie": {1: "咩", 2: None, 3: None, 4: "灭", 5: None},
    "miao": {1: "喵", 2: "苗", 3: "秒", 4: "妙", 5: None},
    "miu": {1: None, 2: None, 3: None, 4: "谬", 5: None},
    "mian": {1: None, 2: "棉", 3: "免", 4: "面", 5: None},
    "min": {1: None, 2: "民", 3: "敏", 4: None, 5: None},
    "ming": {1: None, 2: "明", 3: None, 4: "命", 5: None},
    "mu": {1: None, 2: "模", 3: "母", 4: "木", 5: None},

    # === f 系列 ===
    "fa": {1: "发", 2: "罚", 3: "法", 4: "发", 5: None},
    "fo": {1: None, 2: "佛", 3: None, 4: None, 5: None},
    "fei": {1: "飞", 2: "肥", 3: "匪", 4: "费", 5: None},
    "fou": {1: None, 2: None, 3: "否", 4: None, 5: None},
    "fan": {1: "翻", 2: "烦", 3: "反", 4: "饭", 5: None},
    "fen": {1: "分", 2: "坟", 3: "粉", 4: "份", 5: None},
    "fang": {1: "方", 2: "房", 3: "仿", 4: "放", 5: None},
    "feng": {1: "风", 2: "逢", 3: "讽", 4: "凤", 5: None},
    "fu": {1: "夫", 2: "福", 3: "府", 4: "父", 5: None},

    # === d 系列 ===
    "da": {1: "搭", 2: "达", 3: "打", 4: "大", 5: None},
    "de": {1: "德", 2: None, 3: None, 4: None, 5: "的"},
    "dai": {1: "呆", 2: None, 3: None, 4: "代", 5: None},
    "dei": {1: None, 2: None, 3: "得", 4: None, 5: None},
    "den": {1: None, 2: None, 3: None, 4: "扽", 5: None},
    "dao": {1: "刀", 2: None, 3: "岛", 4: "到", 5: None},
    "dou": {1: "兜", 2: None, 3: "斗", 4: "豆", 5: None},
    "dan": {1: "单", 2: None, 3: "胆", 4: "但", 5: None},
    "dang": {1: "当", 2: None, 3: "挡", 4: "当", 5: None},
    "deng": {1: "灯", 2: None, 3: "等", 4: "邓", 5: None},
    "dong": {1: "东", 2: None, 3: "懂", 4: "动", 5: None},
    "di": {1: "低", 2: "敌", 3: "底", 4: "地", 5: None},
    "dia": {1: None, 2: None, 3: "嗲", 4: None, 5: None},
    "die": {1: None, 2: "碟", 3: None, 4: None, 5: None},
    "diao": {1: "雕", 2: None, 3: None, 4: "掉", 5: None},
    "diu": {1: "丢", 2: None, 3: None, 4: None, 5: None},
    "dian": {1: "颠", 2: None, 3: "典", 4: "电", 5: None},
    "ding": {1: "丁", 2: None, 3: "顶", 4: "定", 5: None},
    "du": {1: "都", 2: "独", 3: "堵", 4: "度", 5: None},
    "duo": {1: "多", 2: None, 3: "朵", 4: "夺", 5: None},
    "dui": {1: "堆", 2: None, 3: None, 4: "对", 5: None},
    "duan": {1: "端", 2: None, 3: "短", 4: "断", 5: None},
    "dun": {1: "蹲", 2: None, 3: None, 4: "顿", 5: None},

    # === t 系列 ===
    "ta": {1: "他", 2: None, 3: "塔", 4: "踏", 5: None},
    "te": {1: None, 2: None, 3: None, 4: "特", 5: None},
    "tai": {1: "台", 2: "台", 3: None, 4: "太", 5: None},
    "tao": {1: "涛", 2: "桃", 3: None, 4: "套", 5: None},
    "tou": {1: "偷", 2: "头", 3: None, 4: "透", 5: None},
    "tan": {1: "摊", 2: "谈", 3: "坦", 4: "叹", 5: None},
    "tang": {1: "汤", 2: "唐", 3: "躺", 4: "烫", 5: None},
    "teng": {1: None, 2: "腾", 3: None, 4: None, 5: None},
    "tong": {1: "通", 2: "同", 3: "桶", 4: "痛", 5: None},
    "ti": {1: "踢", 2: "题", 3: "体", 4: "替", 5: None},
    "tie": {1: "贴", 2: None, 3: None, 4: None, 5: None},
    "tiao": {1: "挑", 2: "条", 3: None, 4: "跳", 5: None},
    "tian": {1: "天", 2: "田", 3: None, 4: None, 5: None},
    "ting": {1: "听", 2: "庭", 3: None, 4: None, 5: None},
    "tu": {1: "突", 2: "图", 3: "土", 4: "兔", 5: None},
    "tuo": {1: "拖", 2: "驼", 3: None, 4: "脱", 5: None},
    "tui": {1: None, 2: None, 3: "腿", 4: "退", 5: None},
    "tuan": {1: None, 2: "团", 3: None, 4: None, 5: None},
    "tun": {1: "吞", 2: "屯", 3: None, 4: None, 5: None},

    # === n 系列 ===
    "na": {1: None, 2: "拿", 3: "哪", 4: "那", 5: "呐"},
    "ne": {1: None, 2: None, 3: None, 4: None, 5: "呢"},
    "nai": {1: None, 2: None, 3: "奶", 4: "耐", 5: None},
    "nei": {1: None, 2: None, 3: None, 4: "内", 5: None},
    "nao": {1: None, 2: None, 3: "脑", 4: "闹", 5: None},
    "nou": {1: None, 2: None, 3: None, 4: "耨", 5: None},
    "nan": {1: None, 2: "南", 3: None, 4: "难", 5: None},
    "nen": {1: None, 2: None, 3: None, 4: "嫩", 5: None},
    "nang": {1: "囊", 2: "囊", 3: None, 4: None, 5: None},
    "neng": {1: None, 2: "能", 3: None, 4: None, 5: None},
    "nong": {1: None, 2: "农", 3: None, 4: "弄", 5: None},
    "ni": {1: "妮", 2: "泥", 3: "你", 4: "逆", 5: None},
    "nie": {1: "捏", 2: None, 3: None, 4: "聂", 5: None},
    "niao": {1: "鸟", 2: None, 3: "鸟", 4: "尿", 5: None},
    "niu": {1: "妞", 2: "牛", 3: None, 4: None, 5: None},
    "nian": {1: "蔫", 2: "年", 3: "碾", 4: "念", 5: None},
    "nin": {1: None, 2: "您", 3: None, 4: None, 5: None},
    "niang": {1: None, 2: "娘", 3: None, 4: None, 5: None},
    "ning": {1: None, 2: "宁", 3: None, 4: "宁", 5: None},
    "nu": {1: None, 2: None, 3: "努", 4: "怒", 5: None},
    "nuo": {1: "挪", 2: None, 3: None, 4: "诺", 5: None},
    "nuan": {1: None, 2: None, 3: "暖", 4: None, 5: None},
    "nv": {1: None, 2: None, 3: "女", 4: None, 5: None},
    "nve": {1: None, 2: None, 3: None, 4: "虐", 5: None},

    # === l 系列 ===
    "la": {1: "拉", 2: "啦", 3: "喇", 4: "辣", 5: "啦"},
    "le": {1: None, 2: None, 3: None, 4: "乐", 5: "了"},
    "lo": {1: None, 2: None, 3: None, 4: None, 5: "咯"},
    "lai": {1: None, 2: "来", 3: None, 4: "赖", 5: None},
    "lei": {1: None, 2: "雷", 3: "垒", 4: "泪", 5: None},
    "lao": {1: "捞", 2: "劳", 3: "老", 4: None, 5: None},
    "lou": {1: "搂", 2: "楼", 3: "篓", 4: "漏", 5: None},
    "lan": {1: None, 2: "兰", 3: "懒", 4: "烂", 5: None},
    "lang": {1: None, 2: "郎", 3: None, 4: "浪", 5: None},
    "leng": {1: None, 2: None, 3: "冷", 4: None, 5: None},
    "long": {1: None, 2: "龙", 3: "拢", 4: "弄", 5: None},
    "li": {1: None, 2: "离", 3: "里", 4: "力", 5: None},
    "lia": {1: None, 2: None, 3: None, 4: None, 5: "俩"},
    "lie": {1: None, 2: None, 3: None, 4: "列", 5: None},
    "liao": {1: None, 2: "辽", 3: "了", 4: "料", 5: None},
    "liu": {1: "溜", 2: "流", 3: "柳", 4: "六", 5: None},
    "lian": {1: None, 2: "连", 3: "脸", 4: "练", 5: None},
    "lin": {1: None, 2: "林", 3: None, 4: None, 5: None},
    "liang": {1: None, 2: "良", 3: "两", 4: "亮", 5: None},
    "ling": {1: None, 2: "灵", 3: "领", 4: "令", 5: None},
    "lu": {1: None, 2: "炉", 3: "鲁", 4: "路", 5: None},
    "luo": {1: None, 2: "罗", 3: None, 4: "落", 5: None},
    "luan": {1: None, 2: None, 3: None, 4: "乱", 5: None},
    "lun": {1: None, 2: "轮", 3: None, 4: "论", 5: None},
    "lv": {1: None, 2: None, 3: "吕", 4: "绿", 5: None},
    "lve": {1: None, 2: None, 3: None, 4: "略", 5: None},

    # === g 系列 ===
    "ga": {1: "嘎", 2: None, 3: None, 4: None, 5: None},
    "ge": {1: "歌", 2: "革", 3: "葛", 4: "个", 5: None},
    "gai": {1: "该", 2: None, 3: None, 4: "盖", 5: None},
    "gei": {1: None, 2: None, 3: "给", 4: None, 5: None},
    "gao": {1: "高", 2: None, 3: None, 4: "告", 5: None},
    "gou": {1: "沟", 2: "够", 3: "狗", 4: "够", 5: None},
    "gan": {1: "干", 2: "甘", 3: "敢", 4: "干", 5: None},
    "gen": {1: "根", 2: None, 3: None, 4: None, 5: None},
    "gang": {1: "刚", 2: None, 3: None, 4: None, 5: None},
    "geng": {1: "耕", 2: None, 3: None, 4: "更", 5: None},
    "gong": {1: "工", 2: None, 3: "巩", 4: "共", 5: None},
    "gu": {1: "姑", 2: None, 3: "古", 4: "故", 5: None},
    "gua": {1: "瓜", 2: None, 3: "寡", 4: "挂", 5: None},
    "guo": {1: "锅", 2: "国", 3: "果", 4: "过", 5: None},
    "guai": {1: "乖", 2: None, 3: "拐", 4: "怪", 5: None},
    "gui": {1: "归", 2: None, 3: "鬼", 4: "贵", 5: None},
    "guan": {1: "关", 2: None, 3: None, 4: "惯", 5: None},
    "gun": {1: None, 2: None, 3: "滚", 4: "棍", 5: None},
    "guang": {1: "光", 2: None, 3: "广", 4: None, 5: None},

    # === k 系列 ===
    "ka": {1: "卡", 2: None, 3: "咔", 4: None, 5: None},
    "ke": {1: "科", 2: None, 3: "可", 4: "课", 5: None},
    "kai": {1: "开", 2: None, 3: None, 4: None, 5: None},
    "kei": {1: None, 2: None, 3: None, 4: None, 5: None},
    "kao": {1: None, 2: None, 3: "考", 4: "靠", 5: None},
    "kou": {1: "抠", 2: None, 3: "口", 4: "扣", 5: None},
    "kan": {1: "看", 2: None, 3: "砍", 4: "看", 5: None},
    "ken": {1: None, 2: None, 3: "肯", 4: None, 5: None},
    "kang": {1: None, 2: None, 3: None, 4: "抗", 5: None},
    "keng": {1: "坑", 2: None, 3: None, 4: None, 5: None},
    "kong": {1: "空", 2: None, 3: "孔", 4: "控", 5: None},
    "ku": {1: "哭", 2: None, 3: "苦", 4: "酷", 5: None},
    "kua": {1: None, 2: None, 3: "垮", 4: "跨", 5: None},
    "kuo": {1: None, 2: None, 3: None, 4: "阔", 5: None},
    "kuai": {1: None, 2: None, 3: None, 4: "快", 5: None},
    "kui": {1: "亏", 2: "葵", 3: None, 4: "溃", 5: None},
    "kuan": {1: None, 2: None, 3: "款", 4: None, 5: None},
    "kun": {1: "昆", 2: None, 3: "捆", 4: "困", 5: None},
    "kuang": {1: None, 2: "狂", 3: None, 4: "况", 5: None},

    # === h 系列 ===
    "ha": {1: "哈", 2: None, 3: None, 4: None, 5: None},
    "he": {1: "喝", 2: "和", 3: None, 4: "贺", 5: None},
    "hai": {1: None, 2: "还", 3: "海", 4: "害", 5: None},
    "hei": {1: "嘿", 2: None, 3: None, 4: "黑", 5: None},
    "hao": {1: "蒿", 2: "豪", 3: "好", 4: "号", 5: None},
    "hou": {1: None, 2: "侯", 3: "吼", 4: "后", 5: None},
    "han": {1: "酣", 2: "含", 3: "喊", 4: "汉", 5: None},
    "hen": {1: None, 2: None, 3: "很", 4: "恨", 5: None},
    "hang": {1: None, 2: "航", 3: None, 4: None, 5: None},
    "heng": {1: "哼", 2: "横", 3: None, 4: None, 5: None},
    "hong": {1: "轰", 2: "红", 3: None, 4: None, 5: None},
    "hu": {1: "呼", 2: "胡", 3: "虎", 4: "户", 5: None},
    "hua": {1: "花", 2: "华", 3: None, 4: "画", 5: None},
    "huo": {1: None, 2: "活", 3: "火", 4: None, 5: None},
    "huai": {1: None, 2: "怀", 3: None, 4: "坏", 5: None},
    "hui": {1: "灰", 2: "回", 3: None, 4: "会", 5: None},
    "huan": {1: "欢", 2: "环", 3: "缓", 4: "换", 5: None},
    "hun": {1: "昏", 2: None, 3: None, 4: "混", 5: None},
    "huang": {1: "荒", 2: "黄", 3: "恍", 4: None, 5: None},

    # === j 系列 ===
    "ji": {1: "机", 2: "及", 3: "几", 4: "记", 5: None},
    "jia": {1: "家", 2: "夹", 3: "甲", 4: "价", 5: None},
    "jie": {1: "接", 2: "节", 3: "姐", 4: "借", 5: None},
    "jiao": {1: "交", 2: None, 3: "脚", 4: "叫", 5: None},
    "jiu": {1: "纠", 2: None, 3: "九", 4: "就", 5: None},
    "jian": {1: "坚", 2: None, 3: "减", 4: "见", 5: None},
    "jin": {1: "金", 2: None, 3: "紧", 4: "进", 5: None},
    "jiang": {1: "江", 2: None, 3: "讲", 4: "将", 5: None},
    "jing": {1: "京", 2: None, 3: "井", 4: "镜", 5: None},
    "jiong": {1: None, 2: None, 3: "窘", 4: None, 5: None},
    "ju": {1: "居", 2: "局", 3: "举", 4: "句", 5: None},
    "jue": {1: None, 2: "决", 3: None, 4: None, 5: None},
    "juan": {1: None, 2: None, 3: "卷", 4: "倦", 5: None},
    "jun": {1: "军", 2: None, 3: None, 4: "俊", 5: None},

    # === q 系列 ===
    "qi": {1: "七", 2: "奇", 3: "起", 4: "气", 5: None},
    "qia": {1: None, 2: None, 3: None, 4: "恰", 5: None},
    "qie": {1: None, 2: None, 3: None, 4: "切", 5: None},
    "qiao": {1: "敲", 2: "桥", 3: "巧", 4: "翘", 5: None},
    "qiu": {1: "秋", 2: "球", 3: None, 4: None, 5: None},
    "qian": {1: "千", 2: "前", 3: "浅", 4: "欠", 5: None},
    "qin": {1: "亲", 2: "秦", 3: None, 4: "勤", 5: None},
    "qiang": {1: "枪", 2: "强", 3: None, 4: "强", 5: None},
    "qing": {1: "清", 2: "情", 3: "请", 4: "庆", 5: None},
    "qiong": {1: None, 2: "穷", 3: None, 4: None, 5: None},
    "qu": {1: "区", 2: "渠", 3: "取", 4: "去", 5: None},
    "que": {1: None, 2: None, 3: None, 4: "确", 5: None},
    "quan": {1: "圈", 2: "全", 3: "犬", 4: "劝", 5: None},
    "qun": {1: None, 2: "群", 3: None, 4: None, 5: None},

    # === x 系列 ===
    "xi": {1: "西", 2: "习", 3: "洗", 4: "系", 5: None},
    "xia": {1: "虾", 2: None, 3: None, 4: "下", 5: None},
    "xie": {1: None, 2: "协", 3: "写", 4: "谢", 5: None},
    "xiao": {1: "消", 2: None, 3: "小", 4: "笑", 5: None},
    "xiu": {1: "修", 2: None, 3: None, 4: "秀", 5: None},
    "xian": {1: "先", 2: "贤", 3: "显", 4: "现", 5: None},
    "xin": {1: "新", 2: None, 3: None, 4: "信", 5: None},
    "xiang": {1: "香", 2: None, 3: "想", 4: "象", 5: None},
    "xing": {1: "星", 2: "行", 3: "醒", 4: "性", 5: None},
    "xiong": {1: "凶", 2: "熊", 3: None, 4: None, 5: None},
    "xu": {1: "虚", 2: None, 3: "许", 4: "续", 5: None},
    "xue": {1: "靴", 2: "学", 3: None, 4: "雪", 5: None},
    "xuan": {1: "宣", 2: None, 3: "选", 4: None, 5: None},
    "xun": {1: "熏", 2: "巡", 3: None, 4: "训", 5: None},

    # === zh 系列 ===
    "zhi": {1: "知", 2: "直", 3: "纸", 4: "至", 5: None},
    "zha": {1: "扎", 2: None, 3: "炸", 4: "炸", 5: None},
    "zhe": {1: "遮", 2: "折", 3: None, 4: "这", 5: "着"},
    "zhai": {1: "摘", 2: None, 3: "窄", 4: "债", 5: None},
    "zhao": {1: "招", 2: None, 3: "找", 4: "照", 5: None},
    "zhou": {1: "周", 2: None, 3: None, 4: "皱", 5: None},
    "zhan": {1: "沾", 2: None, 3: "展", 4: "站", 5: None},
    "zhen": {1: "真", 2: None, 3: "枕", 4: "阵", 5: None},
    "zhang": {1: "张", 2: None, 3: "掌", 4: "丈", 5: None},
    "zheng": {1: "争", 2: None, 3: "整", 4: "正", 5: None},
    "zhong": {1: "中", 2: None, 3: None, 4: "重", 5: None},
    "zhu": {1: "猪", 2: "竹", 3: "主", 4: "住", 5: None},
    "zhua": {1: "抓", 2: None, 3: None, 4: None, 5: None},
    "zhuo": {1: "桌", 2: None, 3: None, 4: None, 5: None},
    "zhuai": {1: None, 2: None, 3: None, 4: "拽", 5: None},
    "zhui": {1: "追", 2: None, 3: None, 4: "坠", 5: None},
    "zhuan": {1: "专", 2: None, 3: "转", 4: "赚", 5: None},
    "zhun": {1: None, 2: None, 3: "准", 4: None, 5: None},
    "zhuang": {1: "庄", 2: None, 3: None, 4: "壮", 5: None},

    # === ch 系列 ===
    "chi": {1: "吃", 2: "池", 3: "尺", 4: "赤", 5: None},
    "cha": {1: "茶", 2: "查", 3: None, 4: "岔", 5: None},
    "che": {1: "车", 2: None, 3: None, 4: "彻", 5: None},
    "chai": {1: None, 2: "柴", 3: None, 4: None, 5: None},
    "chao": {1: "抄", 2: "朝", 3: "吵", 4: None, 5: None},
    "chou": {1: "抽", 2: None, 3: "丑", 4: "臭", 5: None},
    "chan": {1: None, 2: "馋", 3: "产", 4: None, 5: None},
    "chen": {1: None, 2: "陈", 3: None, 4: "衬", 5: None},
    "chang": {1: "昌", 2: "长", 3: "场", 4: "唱", 5: None},
    "cheng": {1: "撑", 2: "成", 3: None, 4: "称", 5: None},
    "chong": {1: "冲", 2: "虫", 3: None, 4: None, 5: None},
    "chu": {1: "出", 2: "除", 3: "楚", 4: "处", 5: None},
    "chua": {1: "欻", 2: None, 3: None, 4: None, 5: None},
    "chuo": {1: None, 2: None, 3: None, 4: "绰", 5: None},
    "chuai": {1: "揣", 2: None, 3: "揣", 4: None, 5: None},
    "chui": {1: "吹", 2: "垂", 3: None, 4: None, 5: None},
    "chuan": {1: "穿", 2: "传", 3: "船", 4: "串", 5: None},
    "chun": {1: "春", 2: "纯", 3: None, 4: "蠢", 5: None},
    "chuang": {1: "窗", 2: "床", 3: "闯", 4: "创", 5: None},

    # === sh 系列 ===
    "shi": {1: "诗", 2: "十", 3: "使", 4: "是", 5: None},
    "sha": {1: "沙", 2: None, 3: "傻", 4: "厦", 5: None},
    "she": {1: None, 2: None, 3: None, 4: "射", 5: None},
    "shei": {1: None, 2: "谁", 3: None, 4: None, 5: None},
    "shai": {1: None, 2: None, 3: None, 4: "晒", 5: None},
    "shao": {1: "烧", 2: None, 3: "少", 4: "少", 5: None},
    "shou": {1: "收", 2: None, 3: "手", 4: "瘦", 5: None},
    "shan": {1: "山", 2: None, 3: None, 4: "善", 5: None},
    "shen": {1: "深", 2: "神", 3: None, 4: None, 5: "什"},
    "shang": {1: "伤", 2: None, 3: None, 4: "上", 5: None},
    "sheng": {1: "生", 2: None, 3: "省", 4: "剩", 5: None},
    "shu": {1: "书", 2: None, 3: None, 4: "树", 5: None},
    "shua": {1: "刷", 2: None, 3: None, 4: "刷", 5: None},
    "shuo": {1: "说", 2: None, 3: None, 4: None, 5: None},
    "shuai": {1: "摔", 2: None, 3: None, 4: "帅", 5: None},
    "shui": {1: None, 2: None, 3: "水", 4: "睡", 5: None},
    "shuan": {1: "栓", 2: None, 3: None, 4: None, 5: None},
    "shun": {1: None, 2: None, 3: None, 4: "顺", 5: None},
    "shuang": {1: "双", 2: None, 3: "爽", 4: None, 5: None},

    # === r 系列 ===
    "ri": {1: None, 2: None, 3: None, 4: "日", 5: None},
    "re": {1: None, 2: None, 3: None, 4: "热", 5: None},
    "rao": {1: None, 2: "饶", 3: None, 4: "绕", 5: None},
    "rou": {1: None, 2: "柔", 3: None, 4: "肉", 5: None},
    "ran": {1: None, 2: "然", 3: "染", 4: None, 5: None},
    "ren": {1: None, 2: "人", 3: "忍", 4: "认", 5: None},
    "rang": {1: None, 2: None, 3: "嚷", 4: "让", 5: None},
    "reng": {1: None, 2: "仍", 3: None, 4: None, 5: None},
    "rong": {1: None, 2: "容", 3: None, 4: None, 5: None},
    "ru": {1: None, 2: None, 3: None, 4: "入", 5: None},
    "rua": {1: None, 2: None, 3: None, 4: None, 5: None},
    "ruo": {1: None, 2: None, 3: None, 4: "弱", 5: None},
    "rui": {1: None, 2: None, 3: None, 4: "锐", 5: None},
    "ruan": {1: None, 2: None, 3: "软", 4: None, 5: None},
    "run": {1: None, 2: None, 3: None, 4: "润", 5: None},

    # === z 系列 ===
    "zi": {1: "资", 2: None, 3: "子", 4: "字", 5: "子"},
    "za": {1: None, 2: "杂", 3: None, 4: None, 5: None},
    "ze": {1: None, 2: "则", 3: None, 4: None, 5: None},
    "zai": {1: None, 2: None, 3: "宰", 4: "在", 5: None},
    "zei": {1: None, 2: "贼", 3: None, 4: None, 5: None},
    "zao": {1: None, 2: "早", 3: "早", 4: "造", 5: None},
    "zou": {1: None, 2: None, 3: "走", 4: "奏", 5: None},
    "zan": {1: None, 2: None, 3: "咱", 4: "赞", 5: None},
    "zen": {1: None, 2: None, 3: "怎", 4: None, 5: None},
    "zang": {1: "脏", 2: None, 3: "脏", 4: "葬", 5: None},
    "zeng": {1: None, 2: None, 3: None, 4: "赠", 5: None},
    "zong": {1: "宗", 2: None, 3: "总", 4: None, 5: None},
    "zu": {1: None, 2: None, 3: "祖", 4: None, 5: None},
    "zuo": {1: None, 2: None, 3: None, 4: "做", 5: None},
    "zui": {1: None, 2: None, 3: "嘴", 4: "最", 5: None},
    "zuan": {1: "钻", 2: None, 3: None, 4: "钻", 5: None},
    "zun": {1: "尊", 2: None, 3: None, 4: None, 5: None},

    # === c 系列 ===
    "ci": {1: None, 2: "词", 3: None, 4: "次", 5: None},
    "ca": {1: None, 2: None, 3: None, 4: "擦", 5: None},
    "ce": {1: None, 2: None, 3: None, 4: "策", 5: None},
    "cai": {1: "猜", 2: "才", 3: "彩", 4: "菜", 5: None},
    "cao": {1: None, 2: "曹", 3: None, 4: "草", 5: None},
    "cou": {1: None, 2: None, 3: None, 4: "凑", 5: None},
    "can": {1: "参", 2: "残", 3: "惨", 4: "灿", 5: None},
    "cen": {1: None, 2: "岑", 3: None, 4: None, 5: None},
    "cang": {1: "仓", 2: None, 3: None, 4: "藏", 5: None},
    "ceng": {1: None, 2: "层", 3: None, 4: "蹭", 5: None},
    "cong": {1: "聪", 2: "从", 3: None, 4: None, 5: None},
    "cu": {1: None, 2: None, 3: None, 4: "醋", 5: None},
    "cuo": {1: None, 2: None, 3: None, 4: "错", 5: None},
    "cui": {1: None, 2: None, 3: None, 4: "脆", 5: None},
    "cuan": {1: None, 2: None, 3: None, 4: "窜", 5: None},
    "cun": {1: "村", 2: None, 3: None, 4: None, 5: None},

    # === s 系列 ===
    "si": {1: "思", 2: None, 3: "死", 4: "四", 5: None},
    "sa": {1: None, 2: None, 3: "洒", 4: None, 5: None},
    "se": {1: None, 2: None, 3: None, 4: "色", 5: None},
    "sai": {1: "腮", 2: None, 3: None, 4: "赛", 5: None},
    "sao": {1: "骚", 2: None, 3: "扫", 4: None, 5: None},
    "sou": {1: "搜", 2: None, 3: None, 4: None, 5: None},
    "san": {1: "三", 2: None, 3: "散", 4: "散", 5: None},
    "sen": {1: "森", 2: None, 3: None, 4: None, 5: None},
    "sang": {1: "桑", 2: None, 3: "嗓", 4: "丧", 5: None},
    "seng": {1: "僧", 2: None, 3: None, 4: None, 5: None},
    "song": {1: "松", 2: None, 3: None, 4: "送", 5: None},
    "su": {1: None, 2: None, 3: None, 4: "素", 5: None},
    "suo": {1: None, 2: None, 3: "所", 4: None, 5: None},
    "sui": {1: None, 2: "随", 3: None, 4: "碎", 5: None},
    "suan": {1: "酸", 2: None, 3: None, 4: "算", 5: None},
    "sun": {1: None, 2: None, 3: "损", 4: None, 5: None},
}

# Decomposition helper data
INITIAL_AUX = {
    "b": "玻", "p": "坡", "m": "摸", "f": "佛",
    "d": "德", "t": "特", "n": "讷", "l": "勒",
    "g": "哥", "k": "科", "h": "喝",
    "j": "基", "q": "七", "x": "西",
    "zh": "知", "ch": "吃", "sh": "诗", "r": "日",
    "z": "资", "c": "次", "s": "思",
    "y": "衣", "w": "乌"
}

FINAL_AUX = {
    "a": "啊", "o": "喔", "e": "鹅", "i": "衣", "u": "乌", "v": "迂", "ü": "迂",
    "ai": "哀", "ei": "诶", "ao": "熬", "ou": "欧",
    "an": "安", "en": "恩", "ang": "昂", "eng": "鞥", "er": "耳",
    "ia": "呀", "ie": "耶", "iao": "腰", "iu": "优", "iou": "优",
    "ian": "烟", "in": "因", "iang": "央", "ing": "英", "iong": "雍",
    "ua": "蛙", "uo": "窝", "uai": "歪", "ui": "威", "uei": "威",
    "uan": "弯", "un": "温", "uen": "温", "uang": "汪", "ueng": "翁",
    "ue": "约", "ve": "约", "üe": "约", "van": "冤", "üan": "冤", "vn": "晕", "ün": "晕",
    "ong": "翁"
}

# Known initials for parsing
INITIALS = ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l",
            "g", "k", "h", "j", "q", "x", "r", "z", "c", "s", "y", "w"]

# Tone mark mappings
TONE_MARKS = {
    'a': ['ā', 'á', 'ǎ', 'à', 'a'],
    'o': ['ō', 'ó', 'ǒ', 'ò', 'o'],
    'e': ['ē', 'é', 'ě', 'è', 'e'],
    'i': ['ī', 'í', 'ǐ', 'ì', 'i'],
    'u': ['ū', 'ú', 'ǔ', 'ù', 'u'],
    'ü': ['ǖ', 'ǘ', 'ǚ', 'ǜ', 'ü'],
}


def get_initial(pinyin):
    """Extract the initial from a pinyin syllable."""
    for ini in ["zh", "ch", "sh"]:
        if pinyin.startswith(ini):
            return ini
    for ini in INITIALS:
        if pinyin.startswith(ini) and len(ini) == 1:
            if pinyin.startswith(ini) and pinyin != ini:
                return ini
            elif pinyin == ini:
                return ""
    return ""


def parse_pinyin(pinyin):
    """Parse pinyin into initial and final."""
    # Special cases
    if pinyin in ["a", "o", "e", "ai", "ei", "ao", "ou", "an", "en", "ang", "eng", "er"]:
        return "", pinyin

    for ini in ["zh", "ch", "sh"]:
        if pinyin.startswith(ini):
            return ini, pinyin[len(ini):]

    for ini in ["b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h",
                "j", "q", "x", "r", "z", "c", "s", "y", "w"]:
        if pinyin.startswith(ini):
            return ini, pinyin[len(ini):]

    return "", pinyin


def add_tone_mark(pinyin, tone):
    """Add tone mark to pinyin string."""
    if tone == 5:
        return pinyin

    # Rules for tone placement:
    # 1. If there's an 'a' or 'e', it takes the tone mark
    # 2. If there's 'ou', 'o' takes it
    # 3. Otherwise, the second vowel takes it

    # Handle 'v' as 'ü' for display
    display = pinyin.replace("v", "ü")

    vowels = "aeiouü"
    tone_idx = tone - 1

    # Rule: a and e always get the tone
    for i, ch in enumerate(display):
        if ch in ('a', 'e'):
            return display[:i] + TONE_MARKS[ch][tone_idx] + display[i+1:]

    # Rule: ou -> tone on o
    if 'ou' in display:
        i = display.index('o')
        return display[:i] + TONE_MARKS['o'][tone_idx] + display[i+1:]

    # Otherwise: tone on last vowel (actually second vowel in a pair)
    last_vowel_idx = -1
    for i, ch in enumerate(display):
        if ch in vowels:
            last_vowel_idx = i

    if last_vowel_idx >= 0:
        ch = display[last_vowel_idx]
        if ch in TONE_MARKS:
            return display[:last_vowel_idx] + TONE_MARKS[ch][tone_idx] + display[last_vowel_idx+1:]

    return display


def get_decomposition(pinyin):
    """Get the decomposition of a pinyin syllable."""
    initial, final = parse_pinyin(pinyin)

    parts = []
    aux_chars = []

    if initial:
        parts.append(initial)
        aux_chars.append(INITIAL_AUX.get(initial, initial))

    # Determine medial and main final
    if final:
        # Check for medial (i, u, ü between initial and main vowel)
        medial = ""
        remainder = final

        if initial in ["j", "q", "x"]:
            # For j/q/x, 'u' is actually 'ü'
            if final.startswith("u") and len(final) > 1:
                medial = "ü"
                remainder = final[1:]
            elif final == "u":
                # ju/qu/xu -> the u is ü, treat as simple final
                parts.append("ü")
                aux_chars.append("迂")
                remainder = ""
        elif initial in ["b", "p", "m", "f", "d", "t", "n", "l",
                       "g", "k", "h", "zh", "ch", "sh", "r", "z", "c", "s"]:
            if final.startswith("i") and len(final) > 1 and final[1] in "aeou":
                medial = "i"
                remainder = final[1:]
            elif final.startswith("u") and len(final) > 1 and final[1] in "aeio":
                medial = "u"
                remainder = final[1:]

        if medial:
            parts.append(medial)
            aux_chars.append(FINAL_AUX.get(medial, medial))

        # The remaining final
        if remainder:
            # Look up the final in our aux table
            aux = FINAL_AUX.get(remainder, FINAL_AUX.get(final, remainder))
            parts.append(remainder)
            aux_chars.append(aux)

    blend = "".join(aux_chars) + " → " + pinyin if initial else "".join(aux_chars)
    return {"parts": parts, "auxiliary_chars": aux_chars, "blend_method": blend}


def build_syllable_entry(pinyin, tones_dict):
    """Build a single syllable entry."""
    initial, final = parse_pinyin(pinyin)

    tones = []
    for t in range(1, 6):
        char = tones_dict.get(t)
        pinyin_tone = add_tone_mark(pinyin, t)
        tones.append({
            "tone": t,
            "pinyin_tone": pinyin_tone,
            "char": char
        })

    decomp = get_decomposition(pinyin)

    return {
        "pinyin": pinyin,
        "initial": initial,
        "final": final,
        "tones": tones,
        "decomposition": decomp
    }


def generate_full_json():
    """Generate the complete JSON structure."""
    data = {
        "meta": {
            "description": "标准普通话拼音发音穷举表",
            "version": "1.0",
            "total_syllables": len(SYLLABLE_DATA),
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
            {"id": "b", "name": "玻", "ipa": "p"},
            {"id": "p", "name": "坡", "ipa": "pʰ"},
            {"id": "m", "name": "摸", "ipa": "m"},
            {"id": "f", "name": "佛", "ipa": "f"},
            {"id": "d", "name": "得", "ipa": "t"},
            {"id": "t", "name": "特", "ipa": "tʰ"},
            {"id": "n", "name": "讷", "ipa": "n"},
            {"id": "l", "name": "勒", "ipa": "l"},
            {"id": "g", "name": "哥", "ipa": "k"},
            {"id": "k", "name": "科", "ipa": "kʰ"},
            {"id": "h", "name": "喝", "ipa": "x"},
            {"id": "j", "name": "基", "ipa": "tɕ"},
            {"id": "q", "name": "欺", "ipa": "tɕʰ"},
            {"id": "x", "name": "希", "ipa": "ɕ"},
            {"id": "zh", "name": "知", "ipa": "ʈʂ"},
            {"id": "ch", "name": "吃", "ipa": "ʈʂʰ"},
            {"id": "sh", "name": "诗", "ipa": "ʂ"},
            {"id": "r", "name": "日", "ipa": "ʐ"},
            {"id": "z", "name": "资", "ipa": "ts"},
            {"id": "c", "name": "次", "ipa": "tsʰ"},
            {"id": "s", "name": "思", "ipa": "s"},
            {"id": "y", "name": "衣", "ipa": "j"},
            {"id": "w", "name": "乌", "ipa": "w"}
        ],
        "finals": {
            "single": [
                {"id": "a", "name": "啊", "ipa": "a"},
                {"id": "o", "name": "喔", "ipa": "o"},
                {"id": "e", "name": "鹅", "ipa": "ɤ"},
                {"id": "i", "name": "衣", "ipa": "i"},
                {"id": "u", "name": "乌", "ipa": "u"},
                {"id": "ü", "name": "迂", "ipa": "y", "file_id": "v"}
            ],
            "compound": [
                {"id": "ai", "name": "哀", "ipa": "ai"},
                {"id": "ei", "name": "诶", "ipa": "ei"},
                {"id": "ui", "display": "uei", "name": "威", "ipa": "uei"},
                {"id": "ao", "name": "熬", "ipa": "au"},
                {"id": "ou", "name": "欧", "ipa": "ou"},
                {"id": "iu", "display": "iou", "name": "优", "ipa": "iou"},
                {"id": "ie", "name": "耶", "ipa": "ie"},
                {"id": "üe", "name": "约", "ipa": "ye", "file_id": "ve"}
            ],
            "special": [
                {"id": "er", "name": "耳", "ipa": "ɚ"}
            ],
            "nasal_front": [
                {"id": "an", "name": "安", "ipa": "an"},
                {"id": "en", "name": "恩", "ipa": "ən"},
                {"id": "in", "name": "因", "ipa": "in"},
                {"id": "un", "display": "uen", "name": "温", "ipa": "uən"},
                {"id": "ün", "name": "晕", "ipa": "yn", "file_id": "vn"}
            ],
            "nasal_back": [
                {"id": "ang", "name": "昂", "ipa": "aŋ"},
                {"id": "eng", "name": "鞥", "ipa": "əŋ"},
                {"id": "ing", "name": "英", "ipa": "iŋ"},
                {"id": "ong", "name": "翁", "ipa": "uŋ"}
            ]
        },
        "whole_syllables": [
            {"id": "zhi", "char": "知", "note": "zh+特殊韵母-i"},
            {"id": "chi", "char": "吃", "note": "ch+特殊韵母-i"},
            {"id": "shi", "char": "诗", "note": "sh+特殊韵母-i"},
            {"id": "ri", "char": "日", "note": "r+特殊韵母-i"},
            {"id": "zi", "char": "资", "note": "z+特殊韵母-i"},
            {"id": "ci", "char": "次", "note": "c+特殊韵母-i"},
            {"id": "si", "char": "思", "note": "s+特殊韵母-i"},
            {"id": "yi", "char": "衣", "note": "零声母+i"},
            {"id": "wu", "char": "乌", "note": "零声母+u"},
            {"id": "yu", "char": "鱼", "note": "零声母+ü"},
            {"id": "ye", "char": "叶", "note": "零声母+ie"},
            {"id": "yue", "char": "月", "note": "零声母+üe"},
            {"id": "yuan", "char": "圆", "note": "零声母+üan"},
            {"id": "yin", "char": "因", "note": "零声母+in"},
            {"id": "yun", "char": "云", "note": "零声母+ün"},
            {"id": "ying", "char": "鹰", "note": "零声母+ing"}
        ],
        "syllables": []
    }

    # Build all syllable entries
    for pinyin, tones in SYLLABLE_DATA.items():
        entry = build_syllable_entry(pinyin, tones)
        data["syllables"].append(entry)

    return data


if __name__ == "__main__":
    data = generate_full_json()

    # Write the pinyin-meta.md file
    with open("pinyin-meta.md", "w", encoding="utf-8") as f:
        f.write("# 汉语拼音发音穷举表\n\n")
        f.write("> 本文件包含标准普通话所有有效拼音音节的完整穷举，用于拼音教学 TTS 系统。\n")
        f.write("> 文件名中 ü 用 v 表示（如 lv, nv）。声调用数字1-5表示（5=轻声）。\n\n")
        f.write("```json\n")
        f.write(json.dumps(data, ensure_ascii=False, indent=2))
        f.write("\n```\n")

    print(f"Generated pinyin-meta.md with {len(data['syllables'])} syllables")

    # Count valid tone entries
    valid_count = 0
    for entry in data["syllables"]:
        for tone in entry["tones"]:
            if tone["char"] is not None:
                valid_count += 1
    print(f"Total valid tone entries (with characters): {valid_count}")
    print(f"Total possible entries (including null): {len(data['syllables']) * 5}")
