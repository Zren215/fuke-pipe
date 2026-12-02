# -*- coding: utf-8 -*-
"""Chinese fuke edit builder (parameterized). Usage: python build_zh.py 03"""
import os, subprocess, sys, json

ITEM = sys.argv[1]
FF = r"D:\Hermes\home\tools\ffmpeg-9.0.1-win32-x64\bin\ffmpeg.exe"
FP = r"D:\Hermes\home\tools\ffmpeg-9.0.1-win32-x64\bin\ffprobe.exe"
MAT = r"D:\fuke-mat"
FONT_ZH = r"C:\Windows\Fonts\msyhbd.ttc"
XF = 0.4

CONFIGS = {
"02": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_02_zh_breeze_v2.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\02-警示粉末",
  "final_name": "02-警示粉末-中文版.mp4",
  "total": 39.69,
  "segs": [
    ("IMG_4484.MOV", 0.0, 0.00, 5.32, 0.98, 0.50, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 5.5, 5.32, 11.52, 0.99, 0.45, False),
    ("IMG_4096.MOV", 0.2, 11.52, 15.60, 0.98, 0.50, True),
    ("IMG_4658.MOV", 0.1, 15.60, 18.61, 0.98, 0.55, True),
    ("IMG_4050.MOV", 0.8, 18.61, 23.53, 1.01, 0.50, True),
    ("IMG_3947.MOV", 0.3, 23.53, 26.96, 1.00, 0.50, False),
    ("NLSR5228.MP4", 0.2, 26.96, 31.30, 1.03, 0.50, True),
    ("HWJJ4333.MP4", 0.0, 31.30, 32.84, 0.99, 0.50, True),
    ("IMG_4115.MOV", 0.4, 32.84, 37.09, 1.00, 0.45, False),
    ("IMG_8194.JPG", 0.0, 37.09, 39.69, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.32, ["别急着买", "不是每种金粉", "都是你看到的样子"]),
    (5.32, 11.52, ["这是我们的铼粉", "先看清楚", "再信不信由你"]),
    (11.52, 18.61, ["黄金先上秤", "粉末再上秤", "全程秤上见，镜头都拍着"]),
    (18.61, 23.53, ["倒进坩埚，烧化它", "中间一刀不剪"]),
    (23.53, 26.96, ["浇出来，你看", "就长这样"]),
    (26.96, 32.84, ["切开，再称一遍", "数字在屏幕上", "镜头前实测"]),
    (32.84, 37.09, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.00, "别急着买"), (3.30, 5.30, "不是每种金粉都真"),
    (5.60, 8.60, "这是我们的铼粉"), (8.90, 11.50, "先看清楚再信"),
    (11.80, 14.80, "黄金先上秤"), (15.10, 18.10, "全程秤上见"),
    (18.90, 21.90, "倒进坩埚烧化"), (22.20, 23.50, "中间一刀不剪"),
    (23.80, 26.90, "浇出来就长这样"), (27.20, 30.20, "切开再称一遍"),
    (30.50, 32.80, "数字在屏幕上"), (33.10, 36.00, "镜头前实测"),
    (36.30, 37.05, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 18.61, "第一步 铼粉称重"), (18.61, 26.96, "第二步 熔炼浇铸"),
    (26.96, 37.09, "第三步 切开检测"), (37.09, 39.69, "成品"),
  ],
  "pips": [
    (0.30, "IMG_4484.MOV", 0.30, "粉末上秤"),
    (12.30, "IMG_4096.MOV", 0.50, "数字看清楚"),
    (19.40, "IMG_4050.MOV", 1.10, "烧化它"),
    (31.50, "HWJJ4333.MP4", 0.20, "镜头前实测"),
  ],
  "endcard": ["下一条：假金条", "跟纯金一模一样", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 37.23,
},
"03": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_03_zh_v2.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\03-假金条",
  "final_name": "03-假金条-中文版.mp4",
  "total": 34.52,
  "segs": [
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 1.0, 0.00, 3.00, 1.00, 0.50, False),
    ("IMG_4569.MOV", 1.2, 3.00, 4.55, 1.01, 0.45, False),
    ("IMG_7906.MOV", 0.0, 4.55, 9.38, 0.99, 0.40, True),
    ("IMG_4678.MOV", 0.2, 9.38, 12.20, 1.02, 0.50, False),
    ("IMG_4145.MOV", 0.1, 12.20, 14.05, 0.98, 0.55, False),
    ("EIXW2860.MOV", 8.0, 14.05, 17.90, 1.00, 0.50, False),
    ("IMG_3947.MOV", 3.4, 17.90, 21.32, 1.03, 0.50, False),
    ("BXFN8551.MP4", 0.2, 21.32, 25.02, 0.99, 0.50, True),
    ("XUQN6007.MP4", 0.0, 25.02, 28.40, 1.01, 0.50, True),
    ("IMG_4019.MOV", 0.0, 28.40, 31.92, 1.00, 0.60, True),
    ("IMG_8024.JPG", 0.0, 31.92, 34.52, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 4.55, ["你看这根金条", "跟纯金一模一样", "但它不是"]),
    (4.55, 9.38, ["秘密就一样东西", "黄金加了我们的铼粉"]),
    (9.38, 14.05, ["一克一克称给你看", "什么都不藏", "全程在镜头前"]),
    (14.05, 17.90, ["熔掉它，你看", "变成液体了"]),
    (17.90, 21.32, ["倒出来，浇成型", "出来就长这样"]),
    (21.32, 25.02, ["切开它", "里面才是真相", "镜头前实测"]),
    (25.02, 29.00, ["这是金合金材料", "不是24K纯金"]),
    (29.00, 31.92, ["做黄金的", "先看清自己买的是什么"]),
  ],
  "cards": [
    (0.30, 3.30, "跟纯金一模一样"), (3.60, 6.60, "但它不是纯金"),
    (6.90, 9.90, "黄金加铼粉"), (10.20, 13.20, "一克一克称"),
    (13.50, 16.50, "什么都不藏"), (16.80, 19.80, "熔掉它"),
    (20.10, 23.10, "浇出来就长这样"), (23.40, 26.40, "切开看真相"),
    (26.70, 29.70, "镜头前实测"), (30.00, 31.90, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 14.05, "第一步 铼粉上秤"), (14.05, 21.32, "第二步 熔炼浇铸"),
    (21.32, 31.92, "第三步 切开检测"), (31.92, 34.52, "成品"),
  ],
  "pips": [
    (0.30, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 1.30, "粉末上秤"),
    (10.40, "IMG_4678.MOV", 0.82, "一克一克称"),
    (21.60, "BXFN8551.MP4", 0.48, "切开看里面"),
    (26.00, "XUQN6007.MP4", 0.98, "镜头前实测"),
  ],
  "endcard": ["下一条：新粉末", "五分钟见分晓", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 32.06,
},
"04": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_04_zh_v2.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\04-新技术5分钟",
  "final_name": "04-新技术5分钟-中文版.mp4",
  "total": 33.80,
  "segs": [
    ("IMG_8038.MOV", 0.0, 0.00, 3.30, 1.00, 0.50, True),
    ("IMG_8037.MOV", 0.0, 3.30, 5.70, 0.99, 0.45, True),
    ("IMG_8008.MOV", 0.0, 5.70, 10.30, 1.01, 0.50, True),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 8.0, 10.30, 15.10, 1.01, 0.50, False),
    ("NAJG9106.MOV", 6.0, 15.10, 19.12, 1.00, 0.50, False),
    ("IMG_4182.MOV", 2.0, 19.12, 23.42, 1.02, 0.55, False),
    ("IMG_4585.JPG", 0.0, 23.42, 25.90, 1.00, 0.50, False),
    ("CKJC6856.MOV", 3.0, 25.90, 28.02, 0.98, 0.50, False),
    ("IMG_4115.MOV", 1.2, 28.02, 31.20, 1.01, 0.40, False),
    ("IMG_8194.JPG", 0.0, 31.20, 33.80, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.70, ["五分钟！新粉末", "同样的黄金", "结果完全不一样"]),
    (5.70, 10.30, ["这是我们最新的铼粉", "听好了", "只给你五分钟"]),
    (10.30, 15.10, ["黄金上秤，粉末上秤", "全程在镜头前"]),
    (15.10, 19.12, ["倒进坩埚，快速烧化", "别眨眼，看好了"]),
    (19.12, 23.42, ["浇出来，五分钟", "从头到尾，就这么快"]),
    (23.42, 28.02, ["切开，再称一遍", "数字在屏幕上", "镜头前实测"]),
    (28.02, 31.20, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "五分钟见分晓"), (3.60, 6.60, "结果完全不一样"),
    (6.90, 9.90, "最新的铼粉"), (10.20, 13.20, "全程上秤"),
    (13.50, 16.50, "镜头前实测"), (16.80, 19.80, "快速烧化"),
    (20.10, 23.10, "五分钟从头到尾"), (23.40, 26.40, "切开再称一遍"),
    (26.70, 29.70, "数字在屏幕上"), (30.00, 31.20, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 15.10, "第一步 铼粉上秤"), (15.10, 23.42, "第二步 熔炼浇铸"),
    (23.42, 31.20, "第三步 切开检测"), (31.20, 33.80, "成品"),
  ],
  "pips": [
    (0.30, "IMG_8038.MOV", 0.30, "粉末倒模"),
    (11.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 8.70, "数字看清楚"),
    (16.00, "NAJG9106.MOV", 6.90, "快速烧化"),
    (26.20, "CKJC6856.MOV", 3.30, "屏幕上实测"),
  ],
  "endcard": ["下一条：42克黄金", "全程上秤没虚的", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 31.34,
},
"05": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_05_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\05-作坊实数",
  "final_name": "05-作坊实数-中文版.mp4",
  "total": 41.07,
  "segs": [
    ("IMG_8209.MOV", 0.0, 0.00, 2.60, 1.01, 0.50, True),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 12.0, 2.60, 4.20, 1.00, 0.52, False),
    ("IMG_4484.MOV", 0.0, 4.20, 9.22, 1.00, 0.52, False),
    ("IMG_4484.MOV", 6.5, 9.22, 13.56, 1.02, 0.48, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 0.0, 13.56, 18.06, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.0, 18.06, 23.92, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.0, 23.92, 27.66, 1.00, 0.50, True),
    ("CKJC6856.MOV", 10.0, 27.66, 34.58, 1.02, 0.45, False),
    ("IMG_4115.MOV", 0.0, 34.58, 38.47, 1.01, 0.50, True),
    ("IMG_7989.JPG", 0.0, 38.47, 41.07, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 9.22, ["42克黄金", "加我们的粉末", "什么都上秤，没一句虚的"]),
    (9.22, 13.56, ["这是我们的铼粉", "没秘密，只有一杆秤"]),
    (13.56, 18.06, ["黄金先上秤", "粉末再上秤", "数字你自己看"]),
    (18.06, 23.92, ["倒进坩埚，烧化它", "中间一刀不剪，全程给你看"]),
    (23.92, 27.66, ["浇出来，你看", "就长这样"]),
    (27.66, 34.58, ["切开，再称一遍", "秤不会说谎", "镜头前实测给你看"]),
    (34.58, 38.47, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "四十二克黄金"), (3.60, 6.60, "什么都上秤"),
    (6.90, 9.20, "没一句虚的"), (9.50, 12.50, "只有一杆秤"),
    (13.80, 16.80, "数字你自己看"), (18.40, 21.40, "一刀不剪"),
    (21.70, 23.90, "全程给你看"), (24.20, 27.20, "浇出来就长这样"),
    (27.90, 30.90, "秤不会说谎"), (31.20, 34.40, "镜头前实测"),
    (34.70, 37.50, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 13.56, "第一步 铼粉上秤"), (13.56, 27.66, "第二步 熔炼浇铸"),
    (27.66, 38.47, "第三步 切开检测"), (38.47, 41.07, "成品"),
  ],
  "pips": [
    (0.30, "IMG_8209.MOV", 0.80, "特写看清"),
    (10.50, "IMG_4484.MOV", 7.80, "称给你看"),
    (20.00, "IMG_4050.MOV", 1.20, "倒进坩埚"),
    (29.50, "CKJC6856.MOV", 11.90, "镜头前实测"),
  ],
  "endcard": ["下一条：混合粉末", "会发生什么", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 38.47,
},
"06": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_06_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\06-混合会发生什么",
  "final_name": "06-混合会发生什么-中文版.mp4",
  "total": 37.26,
  "segs": [
    ("IMG_8032.MOV", 0.05, 0.00, 4.20, 1.01, 0.50, True),
    ("IMG_4692.MOV", 0.0, 4.20, 5.68, 1.00, 0.52, False),
    ("IMG_4692.MOV", 2.5, 5.68, 10.30, 1.02, 0.48, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 5.0, 10.30, 15.68, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.3, 15.68, 19.34, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.0, 19.34, 23.28, 1.00, 0.50, True),
    ("CKJC6856.MOV", 16.0, 23.28, 30.00, 1.02, 0.45, False),
    ("IMG_4115.MOV", 0.6, 30.00, 34.66, 1.01, 0.50, True),
    ("IMG_8026.JPG", 0.0, 34.66, 37.26, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.68, ["黄金碰上粉末", "接下来会发生什么", "答案吓你一跳"]),
    (5.68, 10.30, ["这是我们的铼粉", "你看它把黄金变成了什么"]),
    (10.30, 15.68, ["黄金先上秤", "粉末再上秤", "全程在镜头前"]),
    (15.68, 19.34, ["混在一起，一起烧化", "别眨眼"]),
    (19.34, 23.28, ["浇出来，你看", "就长这样"]),
    (23.28, 30.00, ["切开，再称一遍", "数字在屏幕上", "镜头前实测"]),
    (30.00, 34.66, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "黄金碰上粉末"), (3.60, 5.60, "答案吓你一跳"),
    (5.90, 8.90, "把黄金变成了什么"), (10.60, 13.60, "全程在镜头前"),
    (13.90, 15.60, "粉末再上秤"), (16.00, 19.00, "混在一起烧化"),
    (19.60, 22.60, "浇出来就长这样"), (23.60, 26.60, "切开再称一遍"),
    (26.90, 29.90, "数字在屏幕上"), (30.30, 33.30, "镜头前实测"),
    (33.60, 34.60, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 15.68, "第一步 上秤称重"), (15.68, 23.28, "第二步 混合熔炼"),
    (23.28, 34.66, "第三步 切开检测"), (34.66, 37.26, "成品"),
  ],
  "pips": [
    (0.30, "IMG_8032.MOV", 0.85, "特写看清"),
    (11.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 6.20, "粉末上秤"),
    (17.00, "IMG_4050.MOV", 1.10, "倒进坩埚"),
    (25.00, "CKJC6856.MOV", 17.80, "镜头前实测"),
  ],
  "endcard": ["下一条：小实验", "结果猜不到", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 34.66,
},
"07": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_07_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\07-冶金实验",
  "final_name": "07-冶金实验-中文版.mp4",
  "total": 40.36,
  "segs": [
    ("IMG_4692.MOV", 0.5, 0.00, 2.80, 1.01, 0.50, False),
    ("CKJC6856.MOV", 20.0, 2.80, 6.06, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 7.0, 6.06, 12.76, 1.02, 0.48, False),
    ("IMG_4484.MOV", 3.0, 12.76, 18.04, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.1, 18.04, 23.74, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.2, 23.74, 28.24, 1.00, 0.50, True),
    ("CKJC6856.MOV", 5.0, 28.24, 33.88, 1.02, 0.45, False),
    ("IMG_4115.MOV", 1.5, 33.88, 37.76, 1.01, 0.50, True),
    ("IMG_8024.JPG", 0.0, 37.76, 40.36, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 6.06, ["就一个小实验", "黄金加铼粉", "结果你绝对猜不到"]),
    (6.06, 12.76, ["这是我们的铼粉", "先说好", "仅供材料研究和演示"]),
    (12.76, 18.04, ["黄金上秤，粉末上秤", "全程在镜头前"]),
    (18.04, 23.74, ["倒进坩埚，烧化它", "中间一刀不剪"]),
    (23.74, 28.24, ["浇成一小锭，你看", "出来就长这样"]),
    (28.24, 33.88, ["切开它，镜头前检测", "数字在屏幕上"]),
    (33.88, 37.76, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "就一个小实验"), (3.60, 6.00, "结果猜不到"),
    (6.40, 9.40, "这是我们的铼粉"), (9.70, 12.70, "仅供研究演示"),
    (13.10, 16.10, "全程在镜头前"), (16.40, 18.00, "粉末再上秤"),
    (18.40, 21.40, "中间一刀不剪"), (21.70, 23.70, "烧化它"),
    (24.00, 27.00, "浇成一小锭"), (28.50, 31.50, "镜头前检测"),
    (31.80, 33.80, "数字在屏幕上"), (34.10, 37.00, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 18.04, "第一步 上秤称重"), (18.04, 28.24, "第二步 熔炼浇铸"),
    (28.24, 37.76, "第三步 切开检测"), (37.76, 40.36, "成品"),
  ],
  "pips": [
    (0.30, "IMG_4692.MOV", 1.10, "特写看清"),
    (9.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 9.95, "粉末上秤"),
    (20.00, "IMG_4050.MOV", 1.30, "烧化它"),
    (29.50, "CKJC6856.MOV", 6.30, "镜头前实测"),
  ],
  "endcard": ["下一条：切开看里面", "才见真章", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 37.76,
},
"08": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_08_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\08-切开看里面",
  "final_name": "08-切开看里面-中文版.mp4",
  "total": 42.45,
  "segs": [
    ("IMG_4692.MOV", 5.5, 0.00, 2.60, 1.01, 0.50, False),
    ("IMG_4692.MOV", 1.0, 2.60, 5.94, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 2.0, 5.94, 11.94, 1.02, 0.48, False),
    ("IMG_4484.MOV", 4.5, 11.94, 18.82, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.6, 18.82, 22.40, 1.01, 0.52, False),
    ("IMG_4659.MOV", 0.1, 22.40, 25.72, 1.00, 0.50, True),
    ("CKJC6856.MOV", 12.5, 25.72, 35.06, 1.02, 0.45, False),
    ("IMG_4115.MOV", 0.0, 35.06, 39.85, 1.01, 0.50, True),
    ("IMG_8194.JPG", 0.0, 39.85, 42.45, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.94, ["好粉末别只看外面", "切开看里面", "才见真章"]),
    (5.94, 11.94, ["这是我们的铼粉", "品质全在切面里"]),
    (11.94, 18.82, ["黄金上秤，粉末上秤", "全程在镜头前，躲不了"]),
    (18.82, 22.40, ["倒进坩埚，烧化它", "别急"]),
    (22.40, 25.72, ["浇出来，你看", "就长这样"]),
    (25.72, 35.06, ["切开，看里面", "平整均匀", "镜头前实测给你看"]),
    (35.06, 39.85, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "别只看外面"), (3.60, 5.90, "切开才见真章"),
    (6.20, 9.20, "这是我们的铼粉"), (9.50, 11.90, "品质在切面里"),
    (12.20, 15.20, "全程在镜头前"), (15.50, 18.50, "躲不了"),
    (19.10, 22.10, "烧化它别急"), (22.70, 25.50, "浇出来就长这样"),
    (26.00, 29.00, "切开看里面"), (29.30, 32.30, "平整均匀"),
    (32.60, 35.00, "镜头前实测"), (35.30, 38.30, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 18.82, "第一步 上秤称重"), (18.82, 25.72, "第二步 熔炼浇铸"),
    (25.72, 39.85, "第三步 切开检测"), (39.85, 42.45, "成品"),
  ],
  "pips": [
    (0.30, "IMG_4692.MOV", 5.80, "特写看清"),
    (13.00, "IMG_4484.MOV", 5.60, "粉末上秤"),
    (20.00, "IMG_4050.MOV", 1.80, "倒进坩埚"),
    (28.00, "CKJC6856.MOV", 14.80, "镜头前实测"),
  ],
  "endcard": ["下一条：车间实拍", "没花招", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 39.85,
},
"09": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_09_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\09-车间实拍",
  "final_name": "09-车间实拍-中文版.mp4",
  "total": 39.52,
  "segs": [
    ("IMG_7987.MOV", 0.0, 0.00, 2.80, 1.01, 0.50, True),
    ("IMG_4692.MOV", 3.0, 2.80, 5.60, 1.00, 0.52, False),
    ("IMG_4484.MOV", 1.5, 5.60, 10.00, 1.02, 0.48, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 3.5, 10.00, 15.70, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.2, 15.70, 21.10, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.05, 21.10, 26.30, 1.00, 0.50, True),
    ("CKJC6856.MOV", 8.0, 26.30, 31.75, 1.02, 0.45, False),
    ("IMG_4115.MOV", 0.3, 31.75, 36.92, 1.01, 0.50, True),
    ("IMG_8024.JPG", 0.0, 36.92, 39.52, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.60, ["直接车间里拍", "没摄影棚，没花招", "真的就是真的"]),
    (5.60, 10.00, ["这是我们的铼粉", "厂家直供"]),
    (10.00, 15.70, ["黄金上秤，粉末上秤", "全程在镜头前"]),
    (15.70, 21.10, ["倒进坩埚，烧化它", "中间一刀不剪"]),
    (21.10, 26.30, ["浇出来，你看", "就长这样，热乎的"]),
    (26.30, 31.75, ["切开，再称一遍", "数字在屏幕上", "镜头前实测"]),
    (31.75, 36.92, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.10, "车间里实拍"), (3.40, 5.50, "没花招"),
    (5.90, 8.90, "厂家直供"), (10.30, 13.30, "全程在镜头前"),
    (13.60, 15.60, "躲不了"), (16.00, 19.00, "中间一刀不剪"),
    (19.30, 21.00, "烧化它"), (21.40, 24.40, "就长这样"),
    (24.70, 26.20, "热乎的"), (26.60, 29.60, "数字在屏幕上"),
    (29.90, 31.70, "镜头前实测"), (32.10, 35.10, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 15.70, "第一步 上秤称重"), (15.70, 26.30, "第二步 熔炼浇铸"),
    (26.30, 36.92, "第三步 切开检测"), (36.92, 39.52, "成品"),
  ],
  "pips": [
    (0.30, "IMG_7987.MOV", 0.80, "特写看清"),
    (11.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 4.95, "粉末上秤"),
    (17.00, "IMG_4050.MOV", 1.00, "倒进坩埚"),
    (28.00, "CKJC6856.MOV", 9.70, "镜头前实测"),
  ],
  "endcard": ["下一条：黑科技粉末", "它到底黑在哪", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 36.92,
},
"10": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_10_zh_breeze.wav",
  "outdir": r"F:\成片\2026-12-01\中文版\10-黑科技粉末",
  "final_name": "10-黑科技粉末-中文版.mp4",
  "total": 37.90,
  "segs": [
    ("XBIP1956.MP4", 0.0, 0.00, 5.10, 1.01, 0.50, False),
    ("IMG_4692.MOV", 0.8, 5.10, 11.70, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 8.3, 11.70, 17.20, 1.02, 0.48, False),
    ("IMG_4050.MOV", 1.0, 17.20, 20.50, 0.99, 0.50, False),
    ("IMG_4659.MOV", 0.15, 20.50, 25.70, 1.01, 0.52, True),
    ("CKJC6856.MOV", 14.0, 25.70, 31.10, 1.02, 0.45, False),
    ("IMG_4115.MOV", 0.9, 31.10, 35.30, 1.00, 0.50, True),
    ("IMG_7989.JPG", 0.0, 35.30, 37.90, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.10, ["都叫它黑科技粉末", "今天就让你看看", "它到底黑在哪"]),
    (5.10, 11.70, ["这是我们的铼粉", "黑科技，真实演示", "不玩虚的"]),
    (11.70, 17.20, ["粉末先上秤", "黄金再上秤", "全程在镜头前"]),
    (17.20, 20.50, ["倒进坩埚", "一起烧化"]),
    (20.50, 25.70, ["冷却，浇出来", "切开它", "里面外面一个颜色"]),
    (25.70, 31.10, ["数字在屏幕上", "不在我嘴里", "镜头前实测"]),
    (31.10, 35.30, ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.10, "黑科技粉末"), (3.40, 5.00, "到底黑在哪"),
    (5.40, 8.40, "真实演示"), (8.70, 11.50, "不玩虚的"),
    (12.00, 15.00, "全程在镜头前"), (15.30, 17.00, "先粉末后黄金"),
    (17.50, 20.30, "一起烧化"), (20.80, 23.80, "里面外面一个颜色"),
    (24.10, 25.60, "切开它"), (26.00, 29.00, "数字不在嘴里"),
    (29.30, 31.00, "镜头前实测"), (31.40, 34.40, "不是24K纯金"),
  ],
  "steps": [
    (0.00, 17.20, "第一步 上秤称重"), (17.20, 25.70, "第二步 熔炼浇铸"),
    (25.70, 35.30, "第三步 切开检测"), (35.30, 37.90, "成品"),
  ],
  "pips": [
    (0.30, "XBIP1956.MP4", 0.90, "特写看清"),
    (13.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 9.60, "粉末上秤"),
    (18.50, "IMG_4050.MOV", 2.30, "倒进坩埚"),
    (27.50, "CKJC6856.MOV", 15.80, "镜头前实测"),
  ],
  "endcard": ["黑科技", "真演示不玩虚的", "本视频为金合金材料演示", "不是24K纯金"],
  "end_start": 35.30,
},
}

CFG = CONFIGS[ITEM]
WORK = os.path.join(CFG["outdir"], "工作文件")
FINAL = os.path.join(CFG["outdir"], CFG["final_name"])
os.makedirs(WORK, exist_ok=True)
LOG = open(os.path.join(WORK, "build.log"), "w", encoding="utf-8")
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); LOG.write(s + "\n"); LOG.flush()
def run(cmd, name):
    log("RUN", name)
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if r.returncode != 0:
        log("FAIL", name, r.stdout.decode("utf-8", "replace")[-3000:])
        raise SystemExit(1)
    log("OK", name)

SEGS = CFG["segs"]
padded = []
for i, s in enumerate(SEGS):
    d = (s[3] - s[2]) + (XF if i < len(SEGS) - 1 else 0.0)
    padded.append(round(d, 3))
log("padded", padded, "sum", round(sum(padded), 2), "total target", CFG["total"])
if abs(sum(padded) - 0.4 * (len(padded) - 1) - CFG["total"]) > 0.6:
    log("PADDED SUM MISMATCH, abort"); raise SystemExit(3)

def seg_ok(path, L):
    try:
        r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", path], stdout=subprocess.PIPE)
        d = float(r.stdout.decode().strip())
        return abs(d - L) <= 0.35
    except Exception:
        return False

seg_files = []
for i, (fn, inp, ts, te, spd, frac, boom) in enumerate(SEGS):
    L = padded[i]
    src = os.path.join(MAT, fn)
    out = os.path.join(WORK, f"seg{i+1:02d}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 100000 and seg_ok(out, L):
        log("SKIP existing", out); seg_files.append(out); continue
    need = L * spd
    if fn.lower().endswith(".jpg"):
        vf = (f"scale=1620:2880,zoompan=z='1+0.08*on/({L*30:.0f})':d={int(L*30)}:s=1080x1920:fps=30,"
              f"eq=contrast=1.04:saturation=1.06,format=yuv420p,setparams=range=limited")
        cmd = [FF, "-y", "-loop", "1", "-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
               "-filter_complex", f"[0:v]{vf}[v];[1:a]atrim=duration={L}[a]",
               "-map", "[v]", "-map", "[a]", "-t", str(L),
               "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
               "-r", "30", "-c:a", "aac", "-ar", "48000", out]
    else:
        if boom:
            vpre = (f"[0:v]trim=duration={need*0.62:.3f},setpts=PTS-STARTPTS,split[a][b];"
                    f"[b]reverse[rb];[a][rb]concat=n=2:v=1:a=0,trim=duration={need:.3f},setpts=PTS-STARTPTS,")
            apre = f"[0:a]atrim=duration={need:.3f},asetpts=PTS-STARTPTS,"
        else:
            vpre = f"[0:v]trim=duration={need:.3f},setpts=PTS-STARTPTS,"
            apre = f"[0:a]atrim=duration={need:.3f},asetpts=PTS-STARTPTS,"
        vf = (vpre + f"setpts=PTS/{spd},scale=1080:1920:force_original_aspect_ratio=increase,"
              f"crop=1080:1920:x='(in_w-1080)*{frac}':y='(in_h-1920)/2',fps=30,"
              f"eq=contrast=1.04:saturation=1.06,format=yuv420p,setparams=range=limited[v]")
        pr = subprocess.run([FP, "-v", "error", "-select_streams", "a", "-show_entries",
                             "stream=index", "-of", "csv=p=0", src], stdout=subprocess.PIPE)
        has_audio = bool(pr.stdout.strip())
        extra = []
        if not has_audio:
            extra = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            apre = f"[1:a]atrim=duration={need:.3f},asetpts=PTS-STARTPTS,"
        af = apre + f"atempo={spd},aresample=48000[a]"
        cmd = [FF, "-y", "-ss", str(inp), "-i", src] + extra + ["-filter_complex", vf + ";" + af,
               "-map", "[v]", "-map", "[a]", "-t", str(L),
               "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
               "-r", "30", "-c:a", "aac", "-ar", "48000", out]
    run(cmd, f"seg{i+1:02d}")
    if not seg_ok(out, L):
        log("seg bad after render, retry once", out)
        try: os.remove(out)
        except OSError: pass
        run(cmd, f"seg{i+1:02d}r")
        if not seg_ok(out, L):
            log("seg STILL bad, abort", out); raise SystemExit(2)
    seg_files.append(out)

inputs = []
for f in seg_files:
    inputs += ["-i", f]
fc = []
prev_v, prev_a = "0:v", "0:a"
acc = padded[0]
for i in range(1, len(seg_files)):
    off = round(acc - XF, 3)
    vout, aout = f"vx{i}", f"ax{i}"
    fc.append(f"[{prev_v}][{i}:v]xfade=transition=fade:duration={XF}:offset={off}[{vout}]")
    fc.append(f"[{prev_a}][{i}:a]acrossfade=d={XF}[{aout}]")
    prev_v, prev_a = vout, aout
    acc = acc + padded[i] - XF
fc.append(f"[{prev_v}]format=yuv420p,setparams=range=limited[vout]")
fc.append(f"[{prev_a}]aresample=48000[bed]")
joined = os.path.join(WORK, "joined.mp4")
cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(fc),
       "-map", "[vout]", "-map", "[bed]", "-c:v", "libx264", "-profile:v", "high",
       "-level", "4.0", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "48000", joined]
run(cmd, "xfade-join")

# ---------- PIL overlay assets (Chinese only) ----------
from PIL import Image, ImageDraw, ImageFont

def font(size):
    return ImageFont.truetype(FONT_ZH, size)

def fit_font(text, size, maxw):
    while size > 20:
        f = font(size)
        if f.getlength(text) <= maxw:
            return f
        size -= 4
    return font(size)

def draw_center(draw, cx, y, text, f, fill, stroke_w, stroke_fill=(0, 0, 0)):
    w = f.getlength(text)
    draw.text((cx - w / 2, y), text, font=f, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)
    return f.size * 1.12

YELLOW = (255, 212, 0)
WHITE = (255, 255, 255)

overlay_inputs = []
overlay_specs = []  # (start, end, x, y)

def save_img(img, name):
    p = os.path.join(WORK, name)
    img.save(p)
    return p

for i, (st, en, lines) in enumerate(CFG["subs"]):
    img = Image.new("RGBA", (1080, 380), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = 6
    for ln in lines:
        f = fit_font(ln, 76, 960)
        y += draw_center(d, 540, y, ln, f, YELLOW, 6)
    p = save_img(img, f"sub{i+1:02d}.png")
    overlay_inputs.append(p)
    overlay_specs.append((st, en, 0, 1920 - 400))

for i, (st, en, text) in enumerate(CFG["cards"]):
    img = Image.new("RGBA", (1080, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = fit_font(text, 66, 960)
    draw_center(d, 540, 30, text, f, YELLOW, 6)
    p = save_img(img, f"card{i+1:02d}.png")
    overlay_inputs.append(p)
    overlay_specs.append((st, en, 0, 225))

for i, (st, en, text) in enumerate(CFG["steps"]):
    img = Image.new("RGBA", (520, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = fit_font(text, 34, 500)
    d.text((6, 12), text, font=f, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))
    p = save_img(img, f"step{i+1:02d}.png")
    overlay_inputs.append(p)
    overlay_specs.append((st, en, 36, 120))

img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1080, 1920], fill=(0, 0, 0, 90))
ec = CFG["endcard"]
y = 640
f = fit_font(ec[0], 60, 960); y += draw_center(d, 540, y, ec[0], f, WHITE, 5)
f = fit_font(ec[1], 92, 960); y += draw_center(d, 540, y, ec[1], f, YELLOW, 7)
f = font(32)
draw_center(d, 540, 1560, ec[2], f, WHITE, 3)
draw_center(d, 540, 1612, ec[3], f, WHITE, 3)
endcard = save_img(img, "endcard.png")

img = Image.new("RGBA", (340, 340), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.ellipse([5, 5, 335, 335], outline=(255, 40, 40, 255), width=10)
ring = save_img(img, "ring.png")

pip_files = []
for i, (tst, fn, sin, cap) in enumerate(CFG["pips"]):
    src = os.path.join(MAT, fn)
    out = os.path.join(WORK, f"pip{i+1}.mov")
    vf = ("scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
          "crop=960:960:(in_w-960)/2:(in_h-960)/2,scale=340:340,format=rgba,"
          "geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(gt(pow(X-170,2)+pow(Y-170,2),pow(168,2)),0,255)'")
    run([FF, "-y", "-ss", str(sin), "-i", src, "-filter_complex", f"[0:v]{vf}[v]",
         "-map", "[v]", "-t", "2.0", "-c:v", "qtrle", out], f"pip{i+1}")
    pip_files.append((tst, out))
    img = Image.new("RGBA", (360, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = fit_font(cap, 30, 350)
    draw_center(d, 180, 8, cap, f, WHITE, 4)
    cp = save_img(img, f"pipcap{i+1}.png")
    overlay_inputs.append(cp)
    overlay_specs.append((tst, tst + 2.0, 694, 520 + 348))

# ---------- final composite ----------
inputs = ["-i", joined, "-i", CFG["voice"]]
for p in overlay_inputs:
    inputs += ["-i", p]
for _, pf in pip_files:
    inputs += ["-i", pf]
inputs += ["-i", endcard]
for _ in pip_files:
    inputs += ["-i", ring]

total = CFG["total"]
fc = []
cur = "0:v"
for j, (st, en, x, y) in enumerate(overlay_specs):
    idx = 2 + j
    out = f"ov{j}"
    fc.append(f"[{cur}][{idx}:v]overlay={x}:{y}:enable='between(t,{st},{en})'[{out}]")
    cur = out
pip_base = 2 + len(overlay_inputs)
for j, (tst, _) in enumerate(pip_files):
    idx = pip_base + j
    out = f"pp{j}"
    fc.append(f"[{cur}][{idx}:v]overlay=704:520:enable='between(t,{tst},{tst + 2.0})'[{out}]")
    cur = out
ring_base = pip_base + len(pip_files) + 1
for j, (tst, _) in enumerate(pip_files):
    idx = ring_base + j
    out = f"rg{j}"
    fc.append(f"[{cur}][{idx}:v]overlay=704:520:enable='between(t,{tst},{tst + 2.0})'[{out}]")
    cur = out
ec_idx = pip_base + len(pip_files)
fc.append(f"[{cur}][{ec_idx}:v]overlay=0:0:enable='between(t,{CFG['end_start']},{total})'[vpre]")
fc.append("[vpre]format=yuv420p,setparams=range=limited[vfinal]")
fc.append("[0:a]highpass=f=100,volume=0.06[bed]")
fc.append("[1:a]aresample=48000[voice]")
fc.append(f"[bed][voice]amix=inputs=2:duration=longest:dropout_transition=0,atrim=duration={total},loudnorm=I=-14:TP=-1.5:LRA=11[afinal]")
cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(fc),
       "-map", "[vfinal]", "-map", "[afinal]",
       "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
       "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", FINAL]
run(cmd, "final")

r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration,size",
                    "-show_entries", "stream=codec_name,width,height,pix_fmt",
                    "-of", "json", FINAL], stdout=subprocess.PIPE)
info = r.stdout.decode("utf-8", "replace")
log("FINAL INFO", info)
FR = os.path.join(WORK, "frames")
os.makedirs(FR, exist_ok=True)
for t in [1.5, 6, 10.5, 14, 19, 22, 24.8, 27, 30.5, total - 1.2]:
    subprocess.run([FF, "-y", "-ss", str(round(t, 1)), "-i", FINAL, "-frames:v", "1",
                    os.path.join(FR, f"f_{round(t, 1)}.jpg")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
r = subprocess.run([FF, "-i", FINAL, "-af", "volumedetect", "-f", "null", "-"],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
for line in r.stdout.decode("utf-8", "replace").splitlines():
    if "mean_volume" in line or "max_volume" in line:
        log("VOL", line.strip())
with open(os.path.join(WORK, "DONE.txt"), "w", encoding="utf-8") as f:
    f.write("done\n" + info)
log("ALL DONE")
