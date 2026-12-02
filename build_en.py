# -*- coding: utf-8 -*-
"""English 03-10 edit builder - runs on PC2. Logs to build.log, writes DONE.txt at end.
Based on build_en02.py (delivered en02), hardened like build_zh.py:
seg duration verification + retry, setparams range fix, padded-sum check, D:\\fuke-mat sources.
Usage: python build_en.py 03"""
import os, subprocess, sys, json, math

ITEM = sys.argv[1]
FF = r"D:\Hermes\home\tools\ffmpeg-9.0.1-win32-x64\bin\ffmpeg.exe"
FP = r"D:\Hermes\home\tools\ffmpeg-9.0.1-win32-x64\bin\ffprobe.exe"
MAT = r"D:\fuke-mat"
FONT_EN = r"C:\Windows\Fonts\arialbd.ttf"
FONT_ZH = r"C:\Windows\Fonts\msyhbd.ttc"
XF = 0.4

CONFIGS = {
"03": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_03_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\03-假金条",
  "final_name": "03-假金条-英文版.mp4",
  "total": 41.90,
  "end_from": 39.50,
  "segs": [
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 4.0, 3.20, 1.01, 0.50, False),
    ("IMG_4484.MOV", 6.0, 4.90, 1.00, 0.52, False),
    ("IMG_4692.MOV", 2.0, 1.90, 1.02, 0.48, False),
    ("IMG_4484.MOV", 0.5, 5.90, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.4, 3.60, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.1, 4.60, 1.00, 0.50, True),
    ("IMG_4115.MOV", 0.2, 5.50, 1.02, 0.45, True),
    ("CKJC6856.MOV", 17.5, 5.20, 0.99, 0.50, False),
    ("IMG_4692.MOV", 5.0, 4.56, 1.01, 0.52, True),
    ("IMG_8024.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 3.20, ["This bar looks like pure gold.", "It's not."], ["这根金条看着像纯金", "其实不是"]),
    (3.20, 8.10, ["Gold, plus our rhenium powder.", "That's the whole secret, right there."], ["黄金，加上我们的铼粉", "秘密全在这里"]),
    (8.10, 10.00, ["Come on, watch this."], ["来，看好了"]),
    (10.00, 15.90, ["We weigh everything first.", "Nothing hidden, nothing off camera."], ["先把东西都称了", "没藏没掖，全程拍着"]),
    (15.90, 19.50, ["Melt it down.", "Watch it go liquid."], ["烧化它", "看着它变成液体"]),
    (19.50, 24.10, ["Pour it. Cast it.", "This is what comes out."], ["倒出来，浇铸", "出来的就是这样"]),
    (24.10, 29.60, ["Cut it open. The inside tells the truth.", "Tested on camera."], ["切开，里面见真章", "镜头前检测"]),
    (29.60, 34.80, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
    (34.80, 39.36, ["If you work with gold,", "know what you are buying."], ["做黄金的", "得知道自己买的是啥"]),
  ],
  "cards": [
    (0.30, 3.10, "LOOKS LIKE PURE GOLD"), (3.50, 6.40, "PLUS RHENIUM POWDER"),
    (6.70, 9.70, "WATCH THIS"), (10.30, 13.30, "WEIGH EVERYTHING FIRST"),
    (13.60, 15.80, "NOTHING HIDDEN"), (16.20, 19.20, "WATCH IT GO LIQUID"),
    (19.80, 22.80, "THIS IS WHAT COMES OUT"), (24.40, 27.40, "THE INSIDE TELLS THE TRUTH"),
    (27.70, 29.50, "TESTED ON CAMERA"), (29.90, 32.90, "GOLD ALLOY MATERIAL"),
    (33.20, 34.70, "NOT 24K PURE GOLD"), (35.10, 38.10, "KNOW WHAT YOU ARE BUYING"),
  ],
  "pips": [
    (0.30, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 4.30, "PURE GOLD?"),
    (11.00, "IMG_4484.MOV", 1.50, "WEIGH EVERYTHING"),
    (20.50, "IMG_4659.MOV", 0.70, "CAST IT"),
    (30.50, "CKJC6856.MOV", 18.40, "TESTED ON CAMERA"),
  ],
  "endcard": ["FIVE MINUTES.", "START TO FINISH, TESTED."],
},
"04": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_04_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\04-新技术5分钟",
  "final_name": "04-新技术5分钟-英文版.mp4",
  "total": 36.22,
  "end_from": 33.82,
  "segs": [
    ("IMG_8037.MOV", 0.0, 2.20, 1.01, 0.50, True),
    ("IMG_4484.MOV", 2.0, 4.00, 1.00, 0.52, False),
    ("IMG_4692.MOV", 0.2, 3.50, 1.02, 0.48, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 5.5, 3.70, 0.99, 0.50, False),
    ("IMG_4050.MOV", 1.2, 3.80, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.3, 4.00, 1.00, 0.50, True),
    ("IMG_4115.MOV", 2.0, 2.40, 1.02, 0.45, True),
    ("CKJC6856.MOV", 8.5, 4.30, 0.99, 0.50, False),
    ("CKJC6856.MOV", 12.0, 2.90, 1.01, 0.52, False),
    ("IMG_4692.MOV", 3.4, 2.88, 1.00, 0.50, False),
    ("IMG_8194.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 2.20, ["Five minutes.", "That's all it takes."], ["五分钟", "就够了"]),
    (2.20, 6.20, ["New powder, same gold.", "Watch what changes."], ["新粉末，还是那块金", "看好了，变化来了"]),
    (6.20, 9.70, ["This is our newest", "rhenium powder, you see?"], ["这是我们最新款的铼粉", "看见没"]),
    (9.70, 13.40, ["We weigh the gold, then the powder.", "All on camera."], ["先称黄金，再称粉末", "全程镜头拍着"]),
    (13.40, 17.20, ["Into the crucible.", "Melt it down, fast."], ["倒进坩埚", "快速烧化"]),
    (17.20, 21.20, ["Cast it.", "Five minutes, start to finish."], ["浇出来", "五分钟，从头到尾"]),
    (21.20, 23.60, ["Cut it open.", "Weigh it again."], ["切开", "再称一遍"]),
    (23.60, 27.90, ["The numbers are on the screen.", "Tested on camera."], ["数字在屏幕上", "镜头前实测"]),
    (27.90, 33.68, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 2.10, "FIVE MINUTES"), (2.50, 5.50, "NEW POWDER, SAME GOLD"),
    (6.50, 9.50, "OUR NEWEST POWDER"), (10.00, 13.00, "ALL ON CAMERA"),
    (13.70, 16.70, "MELT IT DOWN, FAST"), (17.50, 20.50, "START TO FINISH"),
    (21.50, 23.50, "WEIGH IT AGAIN"), (24.00, 27.00, "NUMBERS ON THE SCREEN"),
    (28.20, 31.20, "GOLD ALLOY MATERIAL"), (31.50, 33.50, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_8037.MOV", 0.70, "FIVE MINUTES"),
    (10.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 6.30, "WEIGH THE GOLD"),
    (18.00, "IMG_4659.MOV", 0.90, "CAST IT"),
    (25.00, "CKJC6856.MOV", 9.90, "TESTED ON CAMERA"),
  ],
  "endcard": ["42 GRAMS.", "WATCH THE SCALE."],
},
"05": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_05_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\05-作坊实数",
  "final_name": "05-作坊实数-英文版.mp4",
  "total": 38.86,
  "end_from": 36.46,
  "segs": [
    ("IMG_4484.MOV", 3.0, 4.60, 1.01, 0.50, False),
    ("IMG_4692.MOV", 4.2, 3.70, 1.00, 0.52, False),
    ("IMG_8032.MOV", 0.0, 3.20, 1.02, 0.48, True),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 0.8, 5.50, 0.99, 0.50, False),
    ("IMG_4050.MOV", 0.8, 3.60, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.2, 2.50, 1.00, 0.50, True),
    ("IMG_4115.MOV", 1.2, 2.70, 1.02, 0.45, True),
    ("CKJC6856.MOV", 4.0, 4.60, 0.99, 0.50, False),
    ("CKJC6856.MOV", 15.0, 2.96, 1.01, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 10.8, 2.96, 1.00, 0.50, False),
    ("IMG_8024.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 4.60, ["42 grams of gold.", "Watch the scale. It doesn't lie."], ["42克黄金", "看秤，它不说谎"]),
    (4.60, 8.30, ["Plus our powder,", "our rhenium powder."], ["加上我们的粉末", "我们的铼粉"]),
    (8.30, 11.50, ["No secrets here.", "Just the scale."], ["这里没秘密", "只有秤"]),
    (11.50, 17.00, ["Gold on the scale first. Then the powder.", "Look at the numbers."], ["黄金先上秤，再上粉末", "看数字"]),
    (17.00, 20.60, ["Into the crucible.", "Melt it down."], ["倒进坩埚", "烧化它"]),
    (20.60, 23.10, ["No cutting out", "the messy part."], ["乱的那段", "一刀不剪"]),
    (23.10, 25.80, ["Cast it.", "This is what comes out."], ["浇出来", "出来的就是这样"]),
    (25.80, 30.40, ["Cut it open. Weigh it again.", "Test it on camera."], ["切开，再称一遍", "镜头前检测"]),
    (30.40, 35.94, ["This is a gold alloy material.", "Not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 2.60, "42 GRAMS OF GOLD"), (2.90, 4.50, "WATCH THE SCALE"),
    (4.90, 7.90, "PLUS RHENIUM POWDER"), (8.60, 11.40, "NO SECRETS HERE"),
    (11.80, 14.80, "GOLD FIRST, THEN POWDER"), (15.10, 16.90, "LOOK AT THE NUMBERS"),
    (17.30, 20.30, "MELT IT DOWN"), (20.90, 23.00, "NOTHING CUT OUT"),
    (23.40, 25.70, "WHAT COMES OUT"), (26.10, 28.90, "WEIGH IT AGAIN"),
    (29.20, 32.20, "TESTED ON CAMERA"), (32.50, 35.50, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_4484.MOV", 3.60, "WATCH THE SCALE"),
    (12.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 1.80, "GOLD ON THE SCALE"),
    (18.00, "IMG_4050.MOV", 1.40, "MELT IT DOWN"),
    (27.00, "CKJC6856.MOV", 5.20, "TESTED ON CAMERA"),
  ],
  "endcard": ["MIX IT WITH GOLD.", "WHAT HAPPENS?"],
},
"06": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_06_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\06-混合会发生什么",
  "final_name": "06-混合会发生什么-英文版.mp4",
  "total": 35.18,
  "end_from": 32.78,
  "segs": [
    ("IMG_8032.MOV", 0.0, 2.80, 1.01, 0.50, True),
    ("IMG_4484.MOV", 5.0, 4.30, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 2.5, 5.10, 1.02, 0.48, False),
    ("IMG_4050.MOV", 1.5, 3.30, 0.99, 0.50, True),
    ("IMG_4659.MOV", 0.6, 3.70, 1.01, 0.52, True),
    ("IMG_4115.MOV", 0.5, 3.20, 1.00, 0.50, True),
    ("CKJC6856.MOV", 6.0, 3.80, 1.02, 0.45, False),
    ("IMG_4692.MOV", 1.5, 6.44, 0.99, 0.50, False),
    ("IMG_7989.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 2.80, ["Gold meets powder.", "And then, watch."], ["黄金遇上粉末", "看好了"]),
    (2.80, 7.10, ["This is our rhenium powder.", "See what it does to gold."], ["这是我们的铼粉", "看它对黄金做了什么"]),
    (7.10, 12.20, ["We weigh the gold first, then the powder.", "All on camera."], ["先称黄金，再称粉末", "全程镜头拍着"]),
    (12.20, 15.50, ["Mix them,", "melt them down together."], ["混在一起", "一起烧化"]),
    (15.50, 19.20, ["Cast it.", "This is what comes out."], ["浇出来", "出来的就是这样"]),
    (19.20, 22.40, ["Cut it open.", "Weigh it again."], ["切开", "再称一遍"]),
    (22.40, 26.20, ["Test it on camera.", "The numbers are on the screen."], ["镜头前检测", "数字在屏幕上"]),
    (26.20, 32.26, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 2.70, "GOLD MEETS POWDER"), (3.10, 6.10, "SEE WHAT IT DOES"),
    (7.40, 10.40, "WEIGH EVERYTHING"), (10.70, 12.10, "ALL ON CAMERA"),
    (12.50, 15.40, "MELT THEM TOGETHER"), (15.80, 18.80, "WHAT COMES OUT"),
    (19.50, 22.30, "WEIGH IT AGAIN"), (22.70, 25.70, "NUMBERS ON THE SCREEN"),
    (26.50, 29.50, "GOLD ALLOY MATERIAL"), (29.80, 32.20, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_8032.MOV", 0.80, "GOLD MEETS POWDER"),
    (8.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 3.90, "WEIGH THE GOLD"),
    (13.50, "IMG_4050.MOV", 2.20, "MELT TOGETHER"),
    (24.00, "CKJC6856.MOV", 7.80, "TESTED ON CAMERA"),
  ],
  "endcard": ["INSIDE THE METAL.", "LET'S LOOK."],
},
"07": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_07_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\07-冶金实验",
  "final_name": "07-冶金实验-英文版.mp4",
  "total": 43.18,
  "end_from": 40.78,
  "segs": [
    ("IMG_4484.MOV", 1.0, 5.30, 1.01, 0.50, False),
    ("IMG_4692.MOV", 0.6, 6.40, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 6.5, 6.00, 1.02, 0.48, False),
    ("IMG_4050.MOV", 0.3, 3.70, 0.99, 0.50, True),
    ("IMG_4659.MOV", 1.0, 2.60, 1.01, 0.52, True),
    ("IMG_4115.MOV", 0.8, 5.20, 1.00, 0.50, True),
    ("CKJC6856.MOV", 10.0, 3.00, 1.02, 0.45, False),
    ("CKJC6856.MOV", 19.5, 2.30, 0.99, 0.50, False),
    ("IMG_4484.MOV", 7.5, 3.07, 1.01, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 10.5, 3.07, 1.00, 0.50, False),
    ("IMG_8194.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.30, ["A lab test.", "Gold plus rhenium powder. Let's see."], ["一次实验室检测", "黄金加铼粉，看好了"]),
    (5.30, 11.70, ["This is our rhenium powder.", "For research and demonstration only."], ["这是我们的铼粉", "仅供材料研究和演示"]),
    (11.70, 17.70, ["We weigh the gold first. Then the powder.", "All on camera."], ["先称黄金，再称粉末", "全程镜头拍着"]),
    (17.70, 21.40, ["Into the crucible.", "Melt it down."], ["倒进坩埚", "烧化它"]),
    (21.40, 24.00, ["No cutting out", "the messy part."], ["乱的那段", "一刀不剪"]),
    (24.00, 29.20, ["Cast it into a small ingot.", "This is what comes out."], ["浇成一小块锭", "出来的就是这样"]),
    (29.20, 32.20, ["Cut it open.", "Test it on camera."], ["切开", "镜头前检测"]),
    (32.20, 34.50, ["The numbers are", "on the screen."], ["数字就在屏幕上"]),
    (34.50, 40.34, ["This is a gold alloy material.", "Not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "A LAB TEST"), (3.60, 5.20, "LET'S SEE"),
    (5.60, 8.60, "OUR RHENIUM POWDER"), (8.90, 11.60, "RESEARCH ONLY"),
    (12.00, 15.00, "WEIGH EVERYTHING"), (15.30, 17.60, "ALL ON CAMERA"),
    (18.00, 21.20, "MELT IT DOWN"), (21.70, 23.90, "NOTHING CUT OUT"),
    (24.30, 27.30, "A SMALL INGOT"), (27.60, 29.10, "WHAT COMES OUT"),
    (29.50, 32.10, "TESTED ON CAMERA"), (32.50, 34.40, "NUMBERS ON THE SCREEN"),
    (34.80, 37.80, "GOLD ALLOY MATERIAL"), (38.10, 40.20, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_4484.MOV", 1.90, "A LAB TEST"),
    (13.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 7.80, "WEIGH THE GOLD"),
    (19.00, "IMG_4050.MOV", 1.00, "MELT IT DOWN"),
    (30.50, "CKJC6856.MOV", 11.30, "TESTED ON CAMERA"),
  ],
  "endcard": ["CUT IT OPEN.", "THE INSIDE TELLS THE TRUTH."],
},
"08": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_08_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\08-切开看里面",
  "final_name": "08-切开看里面-英文版.mp4",
  "total": 38.62,
  "end_from": 36.22,
  "segs": [
    ("IMG_4115.MOV", 0.0, 5.10, 1.01, 0.50, True),
    ("IMG_4692.MOV", 2.2, 5.60, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 1.5, 4.60, 1.02, 0.48, False),
    ("IMG_4050.MOV", 0.5, 4.50, 0.99, 0.50, True),
    ("IMG_4659.MOV", 0.4, 1.90, 1.01, 0.52, True),
    ("IMG_4115.MOV", 2.8, 3.05, 1.00, 0.50, True),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 8.0, 3.05, 1.02, 0.48, False),
    ("CKJC6856.MOV", 16.0, 2.00, 0.99, 0.50, False),
    ("IMG_4484.MOV", 4.0, 6.28, 1.01, 0.52, False),
    ("IMG_8024.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 5.10, ["Don't look at the outside. Cut it open.", "That's where the truth is."], ["别看外面，切开", "真相在里面"]),
    (5.10, 10.70, ["This is our rhenium powder.", "The quality? It's in the cut."], ["这是我们的铼粉", "品质？全在切面里"]),
    (10.70, 15.30, ["We weigh the gold first, then the powder.", "All on camera."], ["先称黄金，再称粉末", "全程镜头拍着"]),
    (15.30, 19.80, ["Into the crucible,", "melt it down, cast it."], ["倒进坩埚", "烧化，浇出来"]),
    (19.80, 21.70, ["This is what comes out."], ["出来的就是这样"]),
    (21.70, 27.80, ["Cut it open. Look at the inside.", "Smooth. Even."], ["切开，看里面", "平整，均匀"]),
    (27.80, 29.80, ["Test it on camera."], ["镜头前检测"]),
    (29.80, 35.50, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "CUT IT OPEN"), (3.60, 5.00, "THE TRUTH IS INSIDE"),
    (5.40, 8.40, "OUR RHENIUM POWDER"), (8.70, 10.60, "QUALITY IS IN THE CUT"),
    (11.00, 14.00, "WEIGH EVERYTHING"), (14.30, 17.30, "ALL ON CAMERA"),
    (17.60, 19.70, "CAST IT"), (20.00, 21.60, "WHAT COMES OUT"),
    (22.00, 25.00, "LOOK AT THE INSIDE"), (25.30, 27.70, "SMOOTH. EVEN."),
    (28.10, 29.70, "TESTED ON CAMERA"), (30.10, 33.10, "GOLD ALLOY MATERIAL"),
    (33.40, 35.40, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_4115.MOV", 0.80, "CUT IT OPEN"),
    (12.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 2.80, "WEIGH THE GOLD"),
    (17.00, "IMG_4050.MOV", 1.20, "MELT IT DOWN"),
    (28.30, "CKJC6856.MOV", 16.50, "TESTED ON CAMERA"),
  ],
  "endcard": ["NO STUDIO.", "STRAIGHT FROM THE WORKSHOP."],
},
"09": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_09_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\09-车间实拍",
  "final_name": "09-车间实拍-英文版.mp4",
  "total": 38.86,
  "end_from": 36.46,
  "segs": [
    ("IMG_7987.MOV", 0.0, 2.15, 1.01, 0.50, True),
    ("IMG_8032.MOV", 0.3, 2.15, 1.00, 0.52, True),
    ("IMG_4484.MOV", 1.8, 4.80, 1.02, 0.48, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 3.0, 4.70, 0.99, 0.50, False),
    ("IMG_4050.MOV", 1.0, 3.30, 1.01, 0.52, True),
    ("IMG_4659.MOV", 0.9, 2.30, 1.00, 0.50, True),
    ("IMG_4115.MOV", 1.5, 3.60, 1.02, 0.45, True),
    ("CKJC6856.MOV", 12.0, 3.10, 0.99, 0.50, False),
    ("CKJC6856.MOV", 18.5, 4.10, 1.01, 0.52, False),
    ("IMG_4484.MOV", 8.6, 3.06, 1.00, 0.50, False),
    ("IMG_4692.MOV", 4.9, 3.06, 1.02, 0.48, False),
    ("IMG_7989.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 4.30, ["No studio, no tricks.", "Straight from the workshop."], ["没摄影棚，没花招", "直接车间里拍"]),
    (4.30, 9.10, ["This is our rhenium powder,", "straight from the factory."], ["这是我们的铼粉", "厂家直供"]),
    (9.10, 13.80, ["We weigh the gold first, then the powder.", "All on camera."], ["先称黄金，再称粉末", "全程镜头拍着"]),
    (13.80, 17.10, ["Into the crucible.", "Melt it down."], ["倒进坩埚", "烧化它"]),
    (17.10, 19.40, ["No cutting out", "the messy part."], ["乱的那段", "一刀不剪"]),
    (19.40, 23.00, ["Cast it.", "This is what comes out."], ["浇出来", "出来的就是这样"]),
    (23.00, 26.10, ["Cut it open.", "Weigh it again."], ["切开", "再称一遍"]),
    (26.10, 30.20, ["Test it on camera.", "The numbers are on the screen."], ["镜头前检测", "数字在屏幕上"]),
    (30.20, 35.90, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.00, "NO STUDIO, NO TRICKS"), (4.60, 7.60, "STRAIGHT FROM THE FACTORY"),
    (9.40, 12.40, "WEIGH EVERYTHING"), (12.70, 13.80, "ALL ON CAMERA"),
    (14.10, 17.00, "MELT IT DOWN"), (17.40, 19.30, "NOTHING CUT OUT"),
    (19.70, 22.70, "WHAT COMES OUT"), (23.30, 26.00, "WEIGH IT AGAIN"),
    (26.40, 29.40, "TESTED ON CAMERA"), (30.50, 33.50, "GOLD ALLOY MATERIAL"),
    (33.80, 35.80, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "IMG_7987.MOV", 0.80, "FROM THE WORKSHOP"),
    (10.50, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 4.40, "WEIGH THE GOLD"),
    (20.50, "IMG_4115.MOV", 2.10, "CAST IT"),
    (27.50, "CKJC6856.MOV", 19.90, "TESTED ON CAMERA"),
  ],
  "endcard": ["BLACK TECHNOLOGY POWDER.", "WATCH WHAT IT DOES."],
},
"10": {
  "voice": r"F:\成片\2026-12-01\工作脚本\配音\full_voice_10_en_approved.wav",
  "outdir": r"F:\成片\2026-12-01\英文版\10-黑科技粉末",
  "final_name": "10-黑科技粉末-英文版.mp4",
  "total": 40.38,
  "end_from": 37.98,
  "segs": [
    ("XBIP1956.MP4", 0.0, 4.20, 1.01, 0.50, True),
    ("IMG_4692.MOV", 0.9, 6.50, 1.00, 0.52, False),
    ("a7f34836e2f73342036e6c859cea9c03_raw.mp4", 8.8, 4.90, 1.02, 0.48, False),
    ("IMG_4050.MOV", 0.1, 4.10, 0.99, 0.50, True),
    ("IMG_4659.MOV", 0.5, 3.00, 1.01, 0.52, True),
    ("IMG_4115.MOV", 2.2, 3.30, 1.00, 0.50, True),
    ("CKJC6856.MOV", 2.0, 1.70, 1.02, 0.45, False),
    ("IMG_4484.MOV", 5.5, 3.80, 0.99, 0.50, False),
    ("CKJC6856.MOV", 8.0, 3.17, 1.01, 0.52, False),
    ("IMG_8032.MOV", 0.5, 3.17, 1.00, 0.50, True),
    ("IMG_8024.JPG", 0.0, 2.54, 1.00, 0.50, False),
  ],
  "subs": [
    (0.00, 4.20, ["They call it black technology powder.", "Watch what it does."], ["都叫它黑科技粉末", "看它到底有什么本事"]),
    (4.20, 10.70, ["This is our rhenium powder.", "Black technology, real demo."], ["这是我们的铼粉", "黑科技，真实演示"]),
    (10.70, 15.60, ["We weigh the powder first, then the gold.", "All on camera."], ["粉末先上秤，黄金再上秤", "全程镜头拍着"]),
    (15.60, 19.70, ["Into the crucible.", "Melt it down together."], ["倒进坩埚", "一起烧化"]),
    (19.70, 22.70, ["Cool it.", "Cut it open."], ["冷却", "切开它"]),
    (22.70, 26.00, ["Inside and outside,", "the same color."], ["里面外面", "一个颜色"]),
    (26.00, 27.70, ["Test it on camera."], ["镜头前检测"]),
    (27.70, 31.50, ["The numbers are on the screen,", "not in my mouth."], ["数字在屏幕上", "不在我嘴里"]),
    (31.50, 37.48, ["This is a gold alloy material,", "not 24K pure gold."], ["这是金合金材料", "不是24K纯金"]),
  ],
  "cards": [
    (0.30, 3.30, "BLACK TECHNOLOGY POWDER"), (4.50, 7.50, "OUR RHENIUM POWDER"),
    (7.80, 10.60, "REAL DEMO"), (11.00, 14.00, "POWDER FIRST, THEN GOLD"),
    (14.30, 15.50, "ALL ON CAMERA"), (15.90, 18.90, "MELT IT DOWN TOGETHER"),
    (20.00, 22.60, "CUT IT OPEN"), (23.00, 25.90, "SAME COLOR INSIDE OUT"),
    (26.20, 27.60, "TESTED ON CAMERA"), (28.00, 31.00, "NOT IN MY MOUTH"),
    (31.80, 34.80, "GOLD ALLOY MATERIAL"), (35.10, 37.40, "NOT 24K PURE GOLD"),
  ],
  "pips": [
    (0.30, "XBIP1956.MP4", 0.90, "BLACK TECHNOLOGY"),
    (12.00, "a7f34836e2f73342036e6c859cea9c03_raw.mp4", 10.10, "POWDER FIRST"),
    (17.00, "IMG_4050.MOV", 0.80, "MELT TOGETHER"),
    (28.50, "IMG_4484.MOV", 6.30, "NUMBERS ON SCREEN"),
  ],
  "endcard": ["BLACK TECHNOLOGY.", "REAL DEMO, NO TRICKS."],
},
}

CFG = CONFIGS[ITEM]
WORK = os.path.join(CFG["outdir"], "工作文件")
OUTDIR = CFG["outdir"]
VOICE = CFG["voice"]
FINAL = os.path.join(OUTDIR, CFG["final_name"])
TOTAL = CFG["total"]
END_FROM = CFG["end_from"]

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

def seg_ok(path, L):
    try:
        r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", path], stdout=subprocess.PIPE)
        d = float(r.stdout.decode().strip())
        return abs(d - L) <= 0.35
    except Exception:
        return False

# ---------- segment plan ----------
SEGS = CFG["segs"]
padded = []
for i, s in enumerate(SEGS):
    d = s[2] + (XF if i < len(SEGS) - 1 else 0.0)
    padded.append(round(d, 3))
log("padded", padded, "sum", round(sum(padded), 2), "total target", TOTAL)
if abs(sum(padded) - XF * (len(padded) - 1) - TOTAL) > 0.6:
    log("PADDED SUM MISMATCH, abort"); raise SystemExit(3)

seg_files = []
for i, (fn, inp, tl, spd, frac, boom) in enumerate(SEGS):
    L = padded[i]
    src = os.path.join(MAT, fn)
    out = os.path.join(WORK, f"seg{i+1:02d}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 100000 and seg_ok(out, L):
        log("SKIP existing", out)
        seg_files.append(out)
        continue
    need = L * spd  # source seconds needed before setpts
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
            apre = (f"[0:a]atrim=duration={need:.3f},asetpts=PTS-STARTPTS,")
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
        aidx = "0:a"
        if not has_audio:
            extra = ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            aidx = "1:a"
            apre = f"[{aidx}]atrim=duration={need:.3f},asetpts=PTS-STARTPTS,"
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

# ---------- xfade / acrossfade chain ----------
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

# ---------- PIL overlay assets ----------
from PIL import Image, ImageDraw, ImageFont

def font(path, size):
    return ImageFont.truetype(path, size)

def fit_font(path, text, size, maxw):
    while size > 20:
        f = font(path, size)
        if f.getlength(text) <= maxw:
            return f
        size -= 4
    return font(path, size)

def draw_center(draw, cx, y, text, f, fill, stroke_w, stroke_fill=(0, 0, 0)):
    w = f.getlength(text)
    draw.text((cx - w / 2, y), text, font=f, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill)
    return f.size * 1.12

YELLOW = (255, 212, 0)
WHITE = (255, 255, 255)

SUBS = CFG["subs"]
CARDS = CFG["cards"]

overlay_inputs = []
overlay_specs = []

def save_img(img, name):
    p = os.path.join(WORK, name)
    img.save(p)
    return p

for i, (st, en, en_lines, zh_lines) in enumerate(SUBS):
    img = Image.new("RGBA", (1080, 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    y = 6
    for ln in en_lines:
        f = fit_font(FONT_EN, ln, 76, 1000)
        y += draw_center(d, 540, y, ln, f, YELLOW, 6)
    y += 2
    for ln in zh_lines:
        f = fit_font(FONT_ZH, ln, 48, 1000)
        y += draw_center(d, 540, y, ln, f, WHITE, 4)
    p = save_img(img, f"sub{i+1:02d}.png")
    overlay_inputs.append(p)
    overlay_specs.append((st, en, 0, 1920 - 380))

for i, (st, en, text) in enumerate(CARDS):
    img = Image.new("RGBA", (1080, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = fit_font(FONT_EN, text, 66, 1000)
    draw_center(d, 540, 30, text, f, YELLOW, 6)
    p = save_img(img, f"card{i+1:02d}.png")
    overlay_inputs.append(p)
    overlay_specs.append((st, en, 0, 225))

# end card (full frame)
img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1080, 1920], fill=(0, 0, 0, 90))
y = 620
f = fit_font(FONT_EN, "NEXT:", 60, 1000); y += draw_center(d, 540, y, "NEXT:", f, WHITE, 5)
f = fit_font(FONT_EN, CFG["endcard"][0], 96, 1000); y += draw_center(d, 540, y, CFG["endcard"][0], f, YELLOW, 7)
f = fit_font(FONT_EN, CFG["endcard"][1], 52, 1000); y += draw_center(d, 540, y, CFG["endcard"][1], f, WHITE, 5)
f = font(FONT_EN, 30)
draw_center(d, 540, 1560, "Disclaimer: material demonstration only.", f, WHITE, 3)
f = font(FONT_ZH, 30)
draw_center(d, 540, 1610, "本视频仅为材料演示", f, WHITE, 3)
endcard = save_img(img, "endcard.png")

# ring for PiP
img = Image.new("RGBA", (340, 340), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.ellipse([5, 5, 335, 335], outline=(255, 40, 40, 255), width=10)
ring = save_img(img, "ring.png")

PIPS = CFG["pips"]
pip_files = []
for i, (tst, fn, sin, cap) in enumerate(PIPS):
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
    f = fit_font(FONT_EN, cap, 30, 350)
    draw_center(d, 180, 8, cap, f, WHITE, 4)
    cp = save_img(img, f"pipcap{i+1}.png")
    overlay_inputs.append(cp)
    overlay_specs.append((tst, tst + 2.0, 694, 520 + 348))

# ---------- final composite ----------
inputs = ["-i", joined, "-i", VOICE]
for p in overlay_inputs:
    inputs += ["-i", p]
for _, pf in pip_files:
    inputs += ["-i", pf]
inputs += ["-i", endcard]
for _ in pip_files:
    inputs += ["-i", ring]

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
fc.append(f"[{cur}][{ec_idx}:v]overlay=0:0:enable='between(t,{END_FROM},{TOTAL})'[vfinal]")
fc.append("[0:a]highpass=f=100,volume=0.06[bed]")
fc.append("[1:a]aresample=48000[voice]")
fc.append(f"[bed][voice]amix=inputs=2:duration=longest:dropout_transition=0,atrim=duration={TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[afinal]")
cmd = [FF, "-y"] + inputs + ["-filter_complex", ";".join(fc),
       "-map", "[vfinal]", "-map", "[afinal]",
       "-c:v", "libx264", "-profile:v", "high", "-level", "4.0", "-pix_fmt", "yuv420p",
       "-r", "30", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", FINAL]
run(cmd, "final")

# ---------- checks ----------
r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration,size",
                    "-show_entries", "stream=codec_name,width,height,pix_fmt",
                    "-of", "json", FINAL], stdout=subprocess.PIPE)
info = r.stdout.decode("utf-8", "replace")
log("FINAL INFO", info)
FR = os.path.join(WORK, "frames")
os.makedirs(FR, exist_ok=True)
for t in [1.5, 6, 10.5, 14, 19, 22, 24.8, 27, 31, 35, 39]:
    if t < TOTAL:
        subprocess.run([FF, "-y", "-ss", str(t), "-i", FINAL, "-frames:v", "1",
                        os.path.join(FR, f"f_{t}.jpg")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
r = subprocess.run([FF, "-i", FINAL, "-af", "volumedetect", "-f", "null", "-"],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
tail = r.stdout.decode("utf-8", "replace")
for line in tail.splitlines():
    if "mean_volume" in line or "max_volume" in line:
        log("VOL", line.strip())
with open(os.path.join(WORK, "DONE.txt"), "w", encoding="utf-8") as f:
    f.write("done\n" + info)
log("ALL DONE")
