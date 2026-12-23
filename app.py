# -*- coding: utf-8 -*-
"""Japanese Learning Studio - Thai interface, Python + Streamlit.
Run: pip install -r requirements.txt && streamlit run app.py
Progress is saved locally in progress.json next to this file.
"""
from __future__ import annotations

import html
import json
import random
from datetime import datetime
from pathlib import Path
from typing import Any

import streamlit as st
import streamlit.components.v1 as components

APP_DIR = Path(__file__).resolve().parent
PROGRESS_FILE = APP_DIR / "progress.json"
LEVELS = ["N5", "N4", "N3", "N2", "N1"]
LEVEL_NAMES = {
    "N5": "เริ่มต้นมาก — ภาษาญี่ปุ่นพื้นฐาน",
    "N4": "พื้นฐาน — ใช้ในชีวิตประจำวันได้มากขึ้น",
    "N3": "ระดับกลาง — เชื่อมพื้นฐานกับภาษาที่ซับซ้อน",
    "N2": "ระดับกลางสูง — เข้าใจบริบทที่หลากหลาย",
    "N1": "ระดับสูง — เข้าใจภาษาญี่ปุ่นในวงกว้าง",
}

# Each vocabulary row: kanji, kana, romaji, Thai meaning, example, example translation
VOCAB: dict[str, list[dict[str, str]]] = {
    "N5": [
        {"kanji":"私","kana":"わたし","romaji":"watashi","meaning":"ฉัน","example":"私は学生です。","translation":"ฉันเป็นนักเรียน"},
        {"kanji":"学生","kana":"がくせい","romaji":"gakusei","meaning":"นักเรียน / นักศึกษา","example":"学生は学校へ行きます。","translation":"นักเรียนไปโรงเรียน"},
        {"kanji":"先生","kana":"せんせい","romaji":"sensei","meaning":"คุณครู / อาจารย์","example":"あの人は先生です。","translation":"คนนั้นเป็นครู"},
        {"kanji":"学校","kana":"がっこう","romaji":"gakkou","meaning":"โรงเรียน","example":"学校は八時に始まります。","translation":"โรงเรียนเริ่มตอนแปดโมง"},
        {"kanji":"友達","kana":"ともだち","romaji":"tomodachi","meaning":"เพื่อน","example":"友達と話します。","translation":"คุยกับเพื่อน"},
        {"kanji":"本","kana":"ほん","romaji":"hon","meaning":"หนังสือ","example":"本を読みます。","translation":"อ่านหนังสือ"},
        {"kanji":"水","kana":"みず","romaji":"mizu","meaning":"น้ำ","example":"水を飲みます。","translation":"ดื่มน้ำ"},
        {"kanji":"食べる","kana":"たべる","romaji":"taberu","meaning":"กิน","example":"パンを食べます。","translation":"กินขนมปัง"},
        {"kanji":"飲む","kana":"のむ","romaji":"nomu","meaning":"ดื่ม","example":"毎朝コーヒーを飲みます。","translation":"ดื่มกาแฟทุกเช้า"},
        {"kanji":"行く","kana":"いく","romaji":"iku","meaning":"ไป","example":"明日、学校へ行きます。","translation":"พรุ่งนี้ไปโรงเรียน"},
        {"kanji":"来る","kana":"くる","romaji":"kuru","meaning":"มา","example":"友達が家に来ます。","translation":"เพื่อนมาที่บ้าน"},
        {"kanji":"見る","kana":"みる","romaji":"miru","meaning":"ดู / มอง","example":"テレビを見ます。","translation":"ดูโทรทัศน์"},
        {"kanji":"今日","kana":"きょう","romaji":"kyou","meaning":"วันนี้","example":"今日は暑いです。","translation":"วันนี้อากาศร้อน"},
        {"kanji":"明日","kana":"あした","romaji":"ashita","meaning":"พรุ่งนี้","example":"明日は休みです。","translation":"พรุ่งนี้เป็นวันหยุด"},
        {"kanji":"昨日","kana":"きのう","romaji":"kinou","meaning":"เมื่อวาน","example":"昨日、映画を見ました。","translation":"เมื่อวานดูหนัง"},
        {"kanji":"大きい","kana":"おおきい","romaji":"ookii","meaning":"ใหญ่","example":"大きい犬がいます。","translation":"มีสุนัขตัวใหญ่"},
        {"kanji":"小さい","kana":"ちいさい","romaji":"chiisai","meaning":"เล็ก","example":"小さい箱です。","translation":"เป็นกล่องใบเล็ก"},
        {"kanji":"好き","kana":"すき","romaji":"suki","meaning":"ชอบ","example":"日本語が好きです。","translation":"ชอบภาษาญี่ปุ่น"},
        {"kanji":"駅","kana":"えき","romaji":"eki","meaning":"สถานีรถไฟ","example":"駅で会いましょう。","translation":"พบกันที่สถานีรถไฟนะ"},
        {"kanji":"時間","kana":"じかん","romaji":"jikan","meaning":"เวลา","example":"時間がありますか。","translation":"มีเวลาไหม"},
    ],
    "N4": [
        {"kanji":"必要","kana":"ひつよう","romaji":"hitsuyou","meaning":"จำเป็น","example":"パスポートが必要です。","translation":"จำเป็นต้องใช้หนังสือเดินทาง"},
        {"kanji":"準備","kana":"じゅんび","romaji":"junbi","meaning":"การเตรียมตัว","example":"旅行の準備をします。","translation":"เตรียมตัวเดินทาง"},
        {"kanji":"連絡","kana":"れんらく","romaji":"renraku","meaning":"ติดต่อ","example":"後で連絡します。","translation":"จะติดต่อไปทีหลัง"},
        {"kanji":"約束","kana":"やくそく","romaji":"yakusoku","meaning":"สัญญา / นัดหมาย","example":"友達と約束があります。","translation":"มีนัดกับเพื่อน"},
        {"kanji":"説明","kana":"せつめい","romaji":"setsumei","meaning":"คำอธิบาย","example":"もう一度説明してください。","translation":"กรุณาอธิบายอีกครั้ง"},
        {"kanji":"経験","kana":"けいけん","romaji":"keiken","meaning":"ประสบการณ์","example":"日本へ行った経験があります。","translation":"มีประสบการณ์เคยไปญี่ปุ่น"},
        {"kanji":"運転","kana":"うんてん","romaji":"unten","meaning":"การขับรถ","example":"父は車を運転します。","translation":"พ่อขับรถ"},
        {"kanji":"遅れる","kana":"おくれる","romaji":"okureru","meaning":"สาย / ล่าช้า","example":"電車が遅れています。","translation":"รถไฟกำลังล่าช้า"},
        {"kanji":"調べる","kana":"しらべる","romaji":"shiraberu","meaning":"ตรวจสอบ / ค้นหา","example":"辞書で意味を調べます。","translation":"ค้นหาความหมายในพจนานุกรม"},
        {"kanji":"比べる","kana":"くらべる","romaji":"kuraberu","meaning":"เปรียบเทียบ","example":"二つの答えを比べます。","translation":"เปรียบเทียบคำตอบสองข้อ"},
        {"kanji":"決める","kana":"きめる","romaji":"kimeru","meaning":"ตัดสินใจ / กำหนด","example":"時間を決めましょう。","translation":"มากำหนดเวลากันเถอะ"},
        {"kanji":"知らせる","kana":"しらせる","romaji":"shiraseru","meaning":"แจ้งให้ทราบ","example":"結果を知らせてください。","translation":"ช่วยแจ้งผลให้ทราบด้วย"},
        {"kanji":"特別","kana":"とくべつ","romaji":"tokubetsu","meaning":"พิเศษ","example":"今日は特別な日です。","translation":"วันนี้เป็นวันพิเศษ"},
        {"kanji":"安心","kana":"あんしん","romaji":"anshin","meaning":"สบายใจ / วางใจ","example":"無事だと聞いて安心しました。","translation":"ได้ยินว่าปลอดภัยแล้วจึงสบายใจ"},
        {"kanji":"場合","kana":"ばあい","romaji":"baai","meaning":"กรณี / สถานการณ์","example":"雨の場合は中止です。","translation":"กรณีฝนตกจะยกเลิก"},
    ],
    "N3": [
        {"kanji":"影響","kana":"えいきょう","romaji":"eikyou","meaning":"ผลกระทบ / อิทธิพล","example":"天気は気分に影響します。","translation":"สภาพอากาศส่งผลต่ออารมณ์"},
        {"kanji":"原因","kana":"げんいん","romaji":"genin","meaning":"สาเหตุ","example":"事故の原因を調べています。","translation":"กำลังตรวจสอบสาเหตุของอุบัติเหตุ"},
        {"kanji":"結果","kana":"けっか","romaji":"kekka","meaning":"ผลลัพธ์","example":"努力の結果が出ました。","translation":"ผลลัพธ์ของความพยายามปรากฏแล้ว"},
        {"kanji":"可能性","kana":"かのうせい","romaji":"kanousei","meaning":"ความเป็นไปได้","example":"成功する可能性があります。","translation":"มีความเป็นไปได้ที่จะประสบความสำเร็จ"},
        {"kanji":"関係","kana":"かんけい","romaji":"kankei","meaning":"ความสัมพันธ์ / เกี่ยวข้อง","example":"これは仕事に関係があります。","translation":"เรื่องนี้เกี่ยวข้องกับงาน"},
        {"kanji":"確認","kana":"かくにん","romaji":"kakunin","meaning":"การตรวจสอบ / ยืนยัน","example":"予約を確認しました。","translation":"ตรวจสอบการจองแล้ว"},
        {"kanji":"表現","kana":"ひょうげん","romaji":"hyougen","meaning":"การแสดงออก / สำนวน","example":"自分の気持ちを表現します。","translation":"แสดงความรู้สึกของตนเอง"},
        {"kanji":"判断","kana":"はんだん","romaji":"handan","meaning":"การตัดสิน / พิจารณา","example":"情報を集めて判断します。","translation":"รวบรวมข้อมูลแล้วจึงตัดสินใจ"},
        {"kanji":"増える","kana":"ふえる","romaji":"fueru","meaning":"เพิ่มขึ้น","example":"利用する人が増えています。","translation":"จำนวนผู้ใช้กำลังเพิ่มขึ้น"},
        {"kanji":"減る","kana":"へる","romaji":"heru","meaning":"ลดลง","example":"ごみを減らしたいです。","translation":"อยากลดปริมาณขยะ"},
        {"kanji":"続ける","kana":"つづける","romaji":"tsuzukeru","meaning":"ทำต่อเนื่อง","example":"毎日勉強を続けています。","translation":"เรียนต่อเนื่องทุกวัน"},
        {"kanji":"直接","kana":"ちょくせつ","romaji":"chokusetsu","meaning":"โดยตรง","example":"担当者に直接聞きました。","translation":"ถามผู้รับผิดชอบโดยตรง"},
    ],
    "N2": [
        {"kanji":"傾向","kana":"けいこう","romaji":"keikou","meaning":"แนวโน้ม","example":"最近、在宅勤務が増える傾向にあります。","translation":"ช่วงนี้มีแนวโน้มทำงานจากบ้านเพิ่มขึ้น"},
        {"kanji":"維持","kana":"いじ","romaji":"iji","meaning":"การรักษาไว้ / คงไว้","example":"健康を維持することが大切です。","translation":"การรักษาสุขภาพให้ดีเป็นสิ่งสำคัญ"},
        {"kanji":"制度","kana":"せいど","romaji":"seido","meaning":"ระบบ / ระเบียบ制度","example":"新しい制度が始まりました。","translation":"ระบบใหม่เริ่มต้นแล้ว"},
        {"kanji":"対象","kana":"たいしょう","romaji":"taishou","meaning":"กลุ่มเป้าหมาย / สิ่งที่เป็นเป้าหมาย","example":"この割引は学生が対象です。","translation":"ส่วนลดนี้มีนักเรียนเป็นกลุ่มเป้าหมาย"},
        {"kanji":"判断","kana":"はんだん","romaji":"handan","meaning":"การพิจารณาตัดสิน","example":"慎重に判断する必要があります。","translation":"จำเป็นต้องพิจารณาอย่างรอบคอบ"},
        {"kanji":"実施","kana":"じっし","romaji":"jisshi","meaning":"การดำเนินการ","example":"調査を来月実施します。","translation":"จะดำเนินการสำรวจเดือนหน้า"},
        {"kanji":"把握","kana":"はあく","romaji":"haaku","meaning":"การทำความเข้าใจ / จับประเด็น","example":"状況を正確に把握してください。","translation":"กรุณาทำความเข้าใจสถานการณ์ให้ถูกต้อง"},
        {"kanji":"負担","kana":"ふたん","romaji":"futan","meaning":"ภาระ","example":"費用の負担が大きいです。","translation":"ภาระค่าใช้จ่ายสูง"},
        {"kanji":"適切","kana":"てきせつ","romaji":"tekisetsu","meaning":"เหมาะสม","example":"適切な方法を選びましょう。","translation":"เลือกวิธีที่เหมาะสมกันเถอะ"},
        {"kanji":"主張","kana":"しゅちょう","romaji":"shuchou","meaning":"ข้อกล่าว / จุดยืน / การยืนยันความเห็น","example":"筆者の主張を読み取ります。","translation":"อ่านจับประเด็นข้อเสนอของผู้เขียน"},
    ],
    "N1": [
        {"kanji":"促進","kana":"そくしん","romaji":"sokushin","meaning":"การส่งเสริม / เร่งให้เกิด","example":"地域交流を促進する活動です。","translation":"เป็นกิจกรรมส่งเสริมการแลกเปลี่ยนในชุมชน"},
        {"kanji":"妥当","kana":"だとう","romaji":"datou","meaning":"สมเหตุสมผล / เหมาะสม","example":"妥当な判断だと思います。","translation":"คิดว่าเป็นการตัดสินใจที่สมเหตุสมผล"},
        {"kanji":"懸念","kana":"けねん","romaji":"kenen","meaning":"ความกังวล / ข้อห่วงใย","example":"安全面への懸念が残っています。","translation":"ยังคงมีข้อกังวลด้านความปลอดภัย"},
        {"kanji":"顕著","kana":"けんちょ","romaji":"kencho","meaning":"เด่นชัด / เห็นได้ชัด","example":"改善の効果が顕著に表れました。","translation":"ผลของการปรับปรุงปรากฏอย่างชัดเจน"},
        {"kanji":"根拠","kana":"こんきょ","romaji":"konkyo","meaning":"หลักฐาน / เหตุผลสนับสนุน","example":"根拠を示して説明してください。","translation":"กรุณาอธิบายโดยแสดงหลักฐานสนับสนุน"},
        {"kanji":"踏まえる","kana":"ふまえる","romaji":"fumaeru","meaning":"คำนึงถึง / ยึดตามข้อมูล","example":"事実を踏まえて検討します。","translation":"พิจารณาโดยคำนึงถึงข้อเท็จจริง"},
        {"kanji":"著しい","kana":"いちじるしい","romaji":"ichijirushii","meaning":"อย่างมาก / โดดเด่นชัดเจน","example":"人口の変化が著しいです。","translation":"การเปลี่ยนแปลงของประชากรมีมากอย่างชัดเจน"},
        {"kanji":"見込む","kana":"みこむ","romaji":"mikomu","meaning":"คาดการณ์ / ประเมินว่าจะเกิด","example":"来年は需要の増加を見込んでいます。","translation":"คาดว่าความต้องการจะเพิ่มขึ้นในปีหน้า"},
        {"kanji":"一層","kana":"いっそう","romaji":"issou","meaning":"ยิ่งขึ้น / มากขึ้นไปอีก","example":"一層の努力が求められます。","translation":"มีการเรียกร้องให้พยายามมากยิ่งขึ้น"},
        {"kanji":"打ち込む","kana":"うちこむ","romaji":"uchikomu","meaning":"ทุ่มเท / มุ่งมั่นทำ","example":"研究に打ち込んでいます。","translation":"กำลังทุ่มเทให้กับการวิจัย"},
    ],
}

GRAMMAR: dict[str, list[dict[str, Any]]] = {
    "N5": [
        {"pattern":"N は N です","meaning":"A เป็น B","explanation":"ใช้ は เพื่อระบุหัวข้อ และ です เพื่อบอกว่าเป็น/คือ อย่างสุภาพ","example":"私は学生です。","translation":"ฉันเป็นนักเรียน","question":"私は学生（　）。","choices":["です","ます","でしたか","ません"],"answer":"です","why":"ประโยคบอกเล่าแบบสุภาพใช้ です"},
        {"pattern":"N を Vます","meaning":"ทำกริยากับกรรม","explanation":"を ใช้แสดงกรรมของกริยา เช่น กินข้าว อ่านหนังสือ","example":"本を読みます。","translation":"อ่านหนังสือ","question":"水（　）飲みます。","choices":["を","に","で","へ"],"answer":"を","why":"น้ำเป็นกรรมของกริยา 飲みます จึงใช้ を"},
        {"pattern":"N に / へ 行きます","meaning":"ไปยังสถานที่","explanation":"に เน้นจุดหมาย ส่วน へ เน้นทิศทาง ใช้กับ 行く ได้ทั้งคู่","example":"学校へ行きます。","translation":"ไปโรงเรียน","question":"日曜日に公園（　）行きます。","choices":["へ","を","が","の"],"answer":"へ","why":"へ ใช้บอกทิศทางหรือจุดหมายของการไป"},
        {"pattern":"い-adjective です","meaning":"คำคุณศัพท์กลุ่ม い","explanation":"คำคุณศัพท์ที่ลงท้ายด้วย い ใช้ขยายคำนามหรือจบประโยคได้","example":"この本はおもしろいです。","translation":"หนังสือเล่มนี้สนุก","question":"このりんごは（　）です。","choices":["おいしい","おいしく","おいしさ","おいしくて"],"answer":"おいしい","why":"รูปปัจจุบันสุภาพของ い-adjective ใช้รูปเดิม + です"},
    ],
    "N4": [
        {"pattern":"～たことがあります","meaning":"เคยมีประสบการณ์ทำ…","explanation":"ใช้รูป た ของกริยา + ことがあります เพื่อเล่าประสบการณ์","example":"日本へ行ったことがあります。","translation":"เคยไปญี่ปุ่น","question":"すしを（　）ことがあります。","choices":["食べた","食べる","食べて","食べない"],"answer":"食べた","why":"รูปประสบการณ์ใช้กริยารูป た + ことがあります"},
        {"pattern":"～ながら","meaning":"ทำสองสิ่งไปพร้อมกัน","explanation":"ต่อท้ายกริยารูปますโดยตัด ます ออก แล้วตามด้วย ながら","example":"音楽を聞きながら勉強します。","translation":"เรียนไปพร้อมกับฟังเพลง","question":"テレビを見（　）ご飯を食べます。","choices":["ながら","たら","ので","まで"],"answer":"ながら","why":"ながら แสดงการทำสองกิจกรรมในเวลาเดียวกัน"},
        {"pattern":"～なければなりません","meaning":"ต้อง… / จำเป็นต้อง…","explanation":"ใช้บอกหน้าที่หรือสิ่งที่จำเป็นต้องทำ","example":"宿題をしなければなりません。","translation":"ต้องทำการบ้าน","question":"明日早く起き（　）。","choices":["なければなりません","てもいいです","たいです","ませんでした"],"answer":"なければなりません","why":"รูปนี้ใช้แสดงความจำเป็นหรือหน้าที่"},
        {"pattern":"～と思います","meaning":"คิดว่า…","explanation":"ใช้แสดงความคิดเห็นหรือความคิดของผู้พูด","example":"この映画はおもしろいと思います。","translation":"คิดว่าหนังเรื่องนี้สนุก","question":"彼は来る（　）。","choices":["と思います","ながら","ことがあります","ところです"],"answer":"と思います","why":"と思います ใช้ตามหลังข้อความที่เป็นความคิด"},
    ],
    "N3": [
        {"pattern":"～ようにする","meaning":"พยายามทำให้เป็นนิสัย / ตั้งใจทำ","explanation":"ใช้กล่าวถึงความพยายามปรับพฤติกรรมให้ทำสิ่งหนึ่งเป็นประจำ","example":"毎日日本語を話すようにしています。","translation":"พยายามพูดภาษาญี่ปุ่นทุกวัน","question":"健康のため、野菜を食べる（　）しています。","choices":["ように","ことに","ために","そうに"],"answer":"ように","why":"ようにする ใช้กับความพยายามทำให้เกิดพฤติกรรม"},
        {"pattern":"～ば～ほど","meaning":"ยิ่ง…ก็ยิ่ง…","explanation":"ใช้แสดงความสัมพันธ์ที่ระดับหนึ่งเพิ่มขึ้นตามอีกระดับหนึ่ง","example":"勉強すればするほど上手になります。","translation":"ยิ่งเรียนก็ยิ่งเก่งขึ้น","question":"考えれば考える（　）、分からなくなります。","choices":["ほど","ため","ので","しか"],"answer":"ほど","why":"รูป ～ば～ほど แปลว่ายิ่ง…ก็ยิ่ง…"},
        {"pattern":"～ことになっている","meaning":"มีกำหนด / เป็นกฎว่า…","explanation":"ใช้กล่าวถึงกฎ ข้อตกลง หรือกำหนดการที่วางไว้","example":"ここでは靴を脱ぐことになっています。","translation":"ที่นี่มีกฎว่าต้องถอดรองเท้า","question":"会議では携帯電話を切る（　）。","choices":["ことになっています","ことにします","ようになります","はずですか"],"answer":"ことになっています","why":"ことになっている แสดงกฎหรือข้อตกลงที่กำหนดไว้"},
        {"pattern":"～おかげで","meaning":"เพราะ… (ผลดี)","explanation":"ใช้บอกสาเหตุที่นำไปสู่ผลลัพธ์ด้านบวก","example":"先生のおかげで合格できました。","translation":"เพราะคุณครูจึงสอบผ่านได้","question":"薬を飲んだ（　）、元気になりました。","choices":["おかげで","せいで","かわりに","うちに"],"answer":"おかげで","why":"อธิบายสาเหตุที่ทำให้เกิดผลดีใช้ おかげで"},
    ],
    "N2": [
        {"pattern":"～に伴って","meaning":"ควบคู่ไปกับ / ตามการเปลี่ยนแปลงของ…","explanation":"ใช้แสดงว่าสิ่งหนึ่งเปลี่ยนแปลงไปพร้อมกับอีกสิ่งหนึ่ง มักใช้ในภาษาเขียน","example":"人口の増加に伴って、交通量も増えた。","translation":"ปริมาณการจราจรเพิ่มขึ้นตามจำนวนประชากร","question":"経済の発展（　）、生活も変化している。","choices":["に伴って","に対して","に限って","に比べて"],"answer":"に伴って","why":"に伴って แสดงการเปลี่ยนแปลงที่เกิดควบคู่กัน"},
        {"pattern":"～わけではない","meaning":"ไม่ได้หมายความว่า…เสมอไป","explanation":"ใช้ปฏิเสธข้อสรุปหรือความเข้าใจแบบเหมารวม","example":"高い物が必ず良いわけではない。","translation":"ของแพงไม่ได้หมายความว่าจะดีเสมอไป","question":"日本人なら誰でも漢字が得意な（　）。","choices":["わけではない","に違いない","ことはない","ものだ"],"answer":"わけではない","why":"ใช้ปฏิเสธความเชื่อแบบเหมารวมว่าไม่จริงเสมอไป"},
        {"pattern":"～に違いない","meaning":"ต้อง…แน่ ๆ / คงจะ…แน่นอน","explanation":"ใช้คาดคะเนโดยผู้พูดมีเหตุผลหรือความมั่นใจสูง","example":"電気がついている。誰かいるに違いない。","translation":"ไฟเปิดอยู่ ต้องมีใครอยู่แน่ ๆ","question":"毎日練習しているから、上達した（　）。","choices":["に違いない","わけにはいかない","にすぎない","ものの"],"answer":"に違いない","why":"ใช้คาดการณ์ด้วยความมั่นใจสูง"},
        {"pattern":"～をめぐって","meaning":"เกี่ยวกับ… / รอบประเด็น… (มีการถกเถียง)","explanation":"มักใช้กับประเด็นที่มีการอภิปราย ขัดแย้ง หรือมีหลายฝ่ายเกี่ยวข้อง","example":"環境問題をめぐって議論が続いている。","translation":"การอภิปรายเกี่ยวกับปัญหาสิ่งแวดล้อมยังดำเนินต่อไป","question":"新しい計画（　）、意見が分かれた。","choices":["をめぐって","にかけて","に応じて","を通じて"],"answer":"をめぐって","why":"をめぐって ใช้กล่าวถึงประเด็นที่มีการอภิปรายหรือขัดแย้ง"},
    ],
    "N1": [
        {"pattern":"～を余儀なくされる","meaning":"ถูกบังคับให้… / จำเป็นต้อง…อย่างหลีกเลี่ยงไม่ได้","explanation":"รูปทางการ ใช้เมื่อสถานการณ์ทำให้ต้องทำบางอย่างโดยไม่เต็มใจ","example":"大雨のため、計画の変更を余儀なくされた。","translation":"เนื่องจากฝนตกหนัก จึงจำเป็นต้องเปลี่ยนแผน","question":"資金不足により、計画の中止（　）。","choices":["を余儀なくされた","にほかならない","をものともせず","に足りない"],"answer":"を余儀なくされた","why":"แสดงการถูกสถานการณ์บังคับให้ต้องทำ"},
        {"pattern":"～に即して","meaning":"โดยยึดตาม… / ให้สอดคล้องกับ…","explanation":"ใช้กล่าวถึงการดำเนินการโดยอิงหลักการ ข้อเท็จจริง หรือสถานการณ์","example":"現場の状況に即して対応する。","translation":"รับมือโดยให้สอดคล้องกับสถานการณ์จริง","question":"実情（　）対策を考える必要がある。","choices":["に即して","を問わず","に先立って","と相まって"],"answer":"に即して","why":"に即して หมายถึงยึดตามหรือให้สอดคล้องกับสิ่งนั้น"},
        {"pattern":"～にほかならない","meaning":"ไม่ใช่อื่นใดนอกจาก… / ก็คือ…นั่นเอง","explanation":"ใช้เน้นย้ำคำอธิบายหรือข้อสรุปอย่างหนักแน่น","example":"成功の理由は努力の積み重ねにほかならない。","translation":"เหตุผลของความสำเร็จก็คือการสั่งสมความพยายามนั่นเอง","question":"今回の成果は、全員の協力（　）。","choices":["にほかならない","を禁じ得ない","に先駆けて","といえども"],"answer":"にほかならない","why":"ใช้ย้ำว่าข้อสรุปนั้นคือสิ่งที่กล่าวมาอย่างแท้จริง"},
        {"pattern":"～を禁じ得ない","meaning":"อด…ไม่ได้ / ไม่อาจห้าม…ได้","explanation":"รูปทางการ ใช้กับความรู้สึกที่เกิดขึ้นอย่างมากจนห้ามไม่ได้","example":"その知らせに驚きを禁じ得ない。","translation":"อดรู้สึกตกใจต่อข่าวนั้นไม่ได้","question":"彼の努力を思うと、感動（　）。","choices":["を禁じ得ない","にたえない","にひきかえ","をよそに"],"answer":"を禁じ得ない","why":"ใช้กับอารมณ์หรือความรู้สึกที่ไม่อาจห้ามได้"},
    ],
}

READING: dict[str, list[dict[str, Any]]] = {
    "N5": [{"title":"วันหยุดของทานากะ","text":"田中さんは日曜日に友達と図書館へ行きました。午前中、本を三冊読みました。午後、近くのレストランで昼ご飯を食べました。","translation":"คุณทานากะไปห้องสมุดกับเพื่อนในวันอาทิตย์ ช่วงเช้าอ่านหนังสือสามเล่ม ช่วงบ่ายกินอาหารกลางวันที่ร้านอาหารใกล้ ๆ","question":"田中さんは日曜日の午前中、何をしましたか。","choices":["อ่านหนังสือ","ดูหนัง","เล่นกีฬา","ทำอาหาร"],"answer":"อ่านหนังสือ","why":"ในข้อความระบุว่า 午前中、本を三冊読みました。"}],
    "N4": [{"title":"การเตรียมตัวเดินทาง","text":"来週、山田さんは家族と京都へ旅行に行く予定です。電車の切符はもう買いましたが、ホテルはまだ予約していません。今晩、インターネットでホテルを探すつもりです。","translation":"สัปดาห์หน้า คุณยามาดะวางแผนไปเที่ยวเกียวโตกับครอบครัว ซื้อตั๋วรถไฟแล้ว แต่ยังไม่ได้จองโรงแรม คืนนี้ตั้งใจจะค้นหาโรงแรมทางอินเทอร์เน็ต","question":"山田さんがまだしていないことは何ですか。","choices":["ซื้อตั๋วรถไฟ","จองโรงแรม","วางแผนไปเกียวโต","คุยกับครอบครัว"],"answer":"จองโรงแรม","why":"ข้อความบอกว่า ホテルはまだ予約していません。"}],
    "N3": [{"title":"การเรียนภาษา","text":"外国語を学ぶとき、毎日長い時間勉強することだけが大切なのではない。短い時間でも、学んだことを何度も使うことで、知識が少しずつ身についていく。例えば、通学中に新しい単語を復習したり、友人と簡単な会話をしたりする方法がある。","translation":"เมื่อเรียนภาษาต่างประเทศ สิ่งสำคัญไม่ได้มีเพียงการเรียนเป็นเวลานานทุกวัน แม้ใช้เวลาสั้น ๆ แต่ถ้านำสิ่งที่เรียนมาใช้ซ้ำหลายครั้ง ความรู้ก็จะค่อย ๆ ติดตัว ตัวอย่างเช่น ทบทวนคำศัพท์ใหม่ระหว่างเดินทางไปเรียน หรือสนทนาง่าย ๆ กับเพื่อน","question":"筆者が大切だと言っていることは何ですか。","choices":["ต้องเรียนวันละหลายชั่วโมงเท่านั้น","ควรนำสิ่งที่เรียนไปใช้ซ้ำ ๆ","ควรจำคำศัพท์โดยไม่ต้องใช้","ควรเรียนคนเดียวเสมอ"],"answer":"ควรนำสิ่งที่เรียนไปใช้ซ้ำ ๆ","why":"ใจความหลักอยู่ที่ 学んだことを何度も使うこと。"}],
    "N2": [{"title":"เทคโนโลยีกับการทำงาน","text":"オンライン会議の普及によって、働く場所の選択肢は広がった。一方で、画面越しでは相手の反応を読み取りにくく、情報共有に時間がかかる場合もある。そのため、便利な道具を導入するだけでなく、目的に応じて対面とオンラインを使い分ける工夫が求められる。","translation":"การแพร่หลายของการประชุมออนไลน์ทำให้ทางเลือกด้านสถานที่ทำงานเพิ่มขึ้น ในอีกด้านหนึ่ง การอ่านปฏิกิริยาของอีกฝ่ายผ่านหน้าจอทำได้ยาก และบางครั้งการแบ่งปันข้อมูลใช้เวลานาน ดังนั้นจึงต้องไม่เพียงนำเครื่องมือที่สะดวกมาใช้ แต่ควรเลือกใช้การพบหน้ากันหรือออนไลน์ให้เหมาะกับวัตถุประสงค์","question":"筆者が必要だと考えている工夫は何ですか。","choices":["ใช้การประชุมออนไลน์ทุกกรณี","ยกเลิกการประชุมแบบพบหน้า","เลือกวิธีประชุมให้เหมาะกับจุดประสงค์","เพิ่มจำนวนการประชุมให้มากขึ้น"],"answer":"เลือกวิธีประชุมให้เหมาะกับจุดประสงค์","why":"ประโยคสุดท้ายเสนอให้使い分けるตามวัตถุประสงค์"}],
    "N1": [{"title":"การประเมินนโยบายสาธารณะ","text":"政策の成否を評価する際、目に見える短期的な成果だけを根拠とするのは適切とは言い難い。施策の影響は、対象となる人々や地域の状況によって異なり、効果が現れるまでに相当の時間を要することもある。したがって、複数の指標を用い、実施前後の変化を長期的な視点から検証する姿勢が不可欠である。","translation":"ในการประเมินความสำเร็จหรือล้มเหลวของนโยบาย การใช้เพียงผลลัพธ์ระยะสั้นที่มองเห็นได้เป็นหลักฐานยังกล่าวได้ว่าไม่เหมาะสม ผลกระทบของมาตรการแตกต่างไปตามสถานการณ์ของผู้คนหรือพื้นที่เป้าหมาย และบางครั้งต้องใช้เวลาพอสมควรกว่าผลจะปรากฏ ดังนั้นจึงจำเป็นต้องใช้ตัวชี้วัดหลายด้านและตรวจสอบความเปลี่ยนแปลงก่อนและหลังดำเนินการจากมุมมองระยะยาว","question":"筆者が政策評価で重視すべきだと述べていることは何ですか。","choices":["ผลระยะสั้นเพียงอย่างเดียว","ความเห็นของผู้กำหนดนโยบาย","ตัวชี้วัดหลายด้านและมุมมองระยะยาว","การประเมินเฉพาะพื้นที่ที่เห็นผลเร็ว"],"answer":"ตัวชี้วัดหลายด้านและมุมมองระยะยาว","why":"ตอนท้ายระบุ複数の指標และ長期的な視点から検証する"}],
}

LISTENING: dict[str, list[dict[str, Any]]] = {
    "N5": [{"sentence":"A：明日は何時に起きますか。 B：六時に起きます。","translation":"A: พรุ่งนี้จะตื่นกี่โมง B: จะตื่นหกโมง","question":"B จะตื่นกี่โมง","choices":["ห้าโมง","หกโมง","เจ็ดโมง","แปดโมง"],"answer":"หกโมง","why":"六時に起きます แปลว่าจะตื่นหกโมง"}],
    "N4": [{"sentence":"女：週末、何をしますか。 男：友達と映画を見に行くつもりです。","translation":"หญิง: สุดสัปดาห์จะทำอะไร ชาย: ตั้งใจจะไปดูหนังกับเพื่อน","question":"ผู้ชายวางแผนจะทำอะไร","choices":["ไปซื้อของ","ไปดูหนัง","ไปทำงาน","ไปเที่ยวทะเล"],"answer":"ไปดูหนัง","why":"映画を見に行くつもりです หมายถึงตั้งใจไปดูหนัง"}],
    "N3": [{"sentence":"男：レポートはもう出しましたか。 女：いいえ、まだです。今夜、資料を確認してから送ります。","translation":"ชาย: ส่งรายงานแล้วหรือยัง หญิง: ยังค่ะ คืนนี้จะตรวจเอกสารก่อนแล้วค่อยส่ง","question":"ผู้หญิงจะทำอะไรก่อนส่งรายงาน","choices":["โทรหาอาจารย์","ตรวจเอกสาร","พิมพ์รายงานใหม่","นัดเพื่อน"],"answer":"ตรวจเอกสาร","why":"資料を確認してから送ります คือจะตรวจเอกสารก่อนแล้วจึงส่ง"}],
    "N2": [{"sentence":"女：会議の資料、今日中に完成しますか。 男：データの確認にもう少し時間が必要ですが、夕方までには共有できると思います。","translation":"หญิง: เอกสารประชุมจะเสร็จภายในวันนี้ไหม ชาย: ต้องใช้เวลาเช็กข้อมูลอีกเล็กน้อย แต่คิดว่าน่าจะแชร์ได้ภายในช่วงเย็น","question":"ผู้ชายคาดว่าจะส่งเอกสารได้เมื่อไร","choices":["ตอนเช้า","ก่อนเที่ยง","ช่วงเย็น","วันพรุ่งนี้"],"answer":"ช่วงเย็น","why":"夕方までには共有できると思います หมายถึงคิดว่าจะแชร์ได้ภายในช่วงเย็น"}],
    "N1": [{"sentence":"男：新制度の導入について、現場から反対意見も出ているそうですね。 女：ええ。ただ、全体の効率を考えれば、試験的に一部の部署で始めて、課題を洗い出すのが現実的ではないでしょうか。","translation":"ชาย: ได้ยินว่ามีความเห็นคัดค้านจากหน้างานเกี่ยวกับการนำระบบใหม่มาใช้ หญิง: ใช่ค่ะ แต่เมื่อพิจารณาประสิทธิภาพโดยรวม การเริ่มทดลองในบางแผนกก่อนแล้วค้นหาปัญหาน่าจะเป็นแนวทางที่เป็นไปได้จริงกว่า","question":"ผู้หญิงเสนอแนวทางใด","choices":["ยกเลิกระบบใหม่ทันที","นำระบบใหม่มาใช้ทุกแผนกพร้อมกัน","ทดลองใช้ในบางแผนกก่อน","ไม่ต้องรับฟังความเห็นจากหน้างาน"],"answer":"ทดลองใช้ในบางแผนกก่อน","why":"試験的に一部の部署で始める คือเริ่มทดลองในบางแผนก"}],
}

KANA_ROWS = [
    ("あ","い","う","え","お"), ("か","き","く","け","こ"),
    ("さ","し","す","せ","そ"), ("た","ち","つ","て","と"),
    ("な","に","ぬ","ね","の"), ("は","ひ","ふ","へ","ほ"),
    ("ま","み","む","め","も"), ("や","","ゆ","","よ"),
    ("ら","り","る","れ","ろ"), ("わ","","","","を"),
    ("ん","","","",""),
]
ROMAJI_ROWS = [
    ("a","i","u","e","o"), ("ka","ki","ku","ke","ko"),
    ("sa","shi","su","se","so"), ("ta","chi","tsu","te","to"),
    ("na","ni","nu","ne","no"), ("ha","hi","fu","he","ho"),
    ("ma","mi","mu","me","mo"), ("ya","","yu","","yo"),
    ("ra","ri","ru","re","ro"), ("wa","","","","wo"),
    ("n","","","",""),
]
KATA_ROWS = [
    ("ア","イ","ウ","エ","オ"), ("カ","キ","ク","ケ","コ"),
    ("サ","シ","ス","セ","ソ"), ("タ","チ","ツ","テ","ト"),
    ("ナ","ニ","ヌ","ネ","ノ"), ("ハ","ヒ","フ","ヘ","ホ"),
    ("マ","ミ","ム","メ","モ"), ("ヤ","","ユ","","ヨ"),
    ("ラ","リ","ル","レ","ロ"), ("ワ","","","","ヲ"),
    ("ン","","","",""),
]

JLPT_TIME = {
    "N5": [("คำศัพท์", 20), ("ไวยากรณ์และการอ่าน", 40), ("การฟัง", 30)],
    "N4": [("คำศัพท์", 25), ("ไวยากรณ์และการอ่าน", 55), ("การฟัง", 35)],
    "N3": [("คำศัพท์", 30), ("ไวยากรณ์และการอ่าน", 70), ("การฟัง", 40)],
    "N2": [("ความรู้ภาษาและการอ่าน", 105), ("การฟัง", 50)],
    "N1": [("ความรู้ภาษาและการอ่าน", 110), ("การฟัง", 55)],
}


def load_progress() -> dict[str, Any]:
    default = {"learned_vocab": [], "learned_kana": [], "quiz_history": [], "study_days": [], "review_vocab": []}
    try:
        if PROGRESS_FILE.exists():
            saved = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
            for key, value in default.items():
                saved.setdefault(key, value)
            return saved
    except Exception:
        pass
    return default


def save_progress() -> None:
    PROGRESS_FILE.write_text(json.dumps(st.session_state.progress, ensure_ascii=False, indent=2), encoding="utf-8")


def mark_study() -> None:
    today = datetime.now().strftime("%Y-%m-%d")
    if today not in st.session_state.progress["study_days"]:
        st.session_state.progress["study_days"].append(today)
        save_progress()


def speech_player(text: str, label: str = "ฟังเสียงภาษาญี่ปุ่น") -> None:
    safe_text = json.dumps(text, ensure_ascii=False)
    safe_label = html.escape(label)
    components.html(
        f"""<div style='font-family: sans-serif; padding:2px 0;'>
        <button id='speakBtn' style='background:#243b67;color:white;border:0;border-radius:10px;padding:9px 15px;font-size:14px;cursor:pointer;'>🔊 {safe_label}</button>
        <span id='voiceStatus' style='margin-left:8px;color:#64748b;font-size:12px;'></span>
        <script>
        const phrase = {safe_text};
        const btn = document.getElementById('speakBtn');
        const status = document.getElementById('voiceStatus');
        btn.addEventListener('click', () => {{
          if (!('speechSynthesis' in window)) {{ status.textContent = 'เบราว์เซอร์นี้ไม่รองรับเสียงอ่าน'; return; }}
          window.speechSynthesis.cancel();
          const utter = new SpeechSynthesisUtterance(phrase);
          utter.lang = 'ja-JP'; utter.rate = 0.85;
          const voices = window.speechSynthesis.getVoices();
          const jaVoice = voices.find(v => v.lang && v.lang.toLowerCase().startsWith('ja'));
          if (jaVoice) utter.voice = jaVoice;
          utter.onstart = () => status.textContent = 'กำลังอ่าน…';
          utter.onend = () => status.textContent = '';
          utter.onerror = () => status.textContent = 'ไม่สามารถเล่นเสียงได้';
          window.speechSynthesis.speak(utter);
        }});
        </script></div>""",
        height=48,
    )


def section_header(title: str, subtitle: str | None = None) -> None:
    st.markdown(f"<div class='section-title'>{title}</div>", unsafe_allow_html=True)
    if subtitle:
        st.markdown(f"<div class='section-subtitle'>{subtitle}</div>", unsafe_allow_html=True)


def get_level_data(data: dict[str, list], level: str) -> list:
    return data.get(level, [])


def quiz_card(question: str, options: list[str], key: str, help_text: str | None = None) -> str | None:
    if help_text:
        st.caption(help_text)
    return st.radio(question, options, index=None, key=key)


def update_vocab_status(item: dict[str, str], level: str, learned: bool) -> None:
    code = f"{level}|{item['kanji']}|{item['kana']}"
    arr = st.session_state.progress["learned_vocab"]
    if learned and code not in arr:
        arr.append(code)
    if not learned and code in arr:
        arr.remove(code)
    save_progress()


def render_home(level: str) -> None:
    section_header("เริ่มต้นเรียนภาษาญี่ปุ่น", "เส้นทางฝึกตั้งแต่ไม่เคยเรียน ไปจนถึงเตรียมสอบ JLPT N5–N1")
    learned = len(st.session_state.progress["learned_vocab"])
    quizzes = st.session_state.progress["quiz_history"]
    avg = round(sum(q["percent"] for q in quizzes) / len(quizzes)) if quizzes else 0
    days = len(st.session_state.progress["study_days"])
    a, b, c = st.columns(3)
    a.metric("คำศัพท์ที่ทำเครื่องหมายว่าเรียนแล้ว", f"{learned} คำ")
    b.metric("จำนวนวันที่เข้าเรียน", f"{days} วัน")
    c.metric("คะแนนแบบทดสอบเฉลี่ย", f"{avg}%" if quizzes else "—")
    st.markdown("<div class='hero-card'><div class='hero-kicker'>YOUR JAPANESE JOURNEY</div><div class='hero-title'>日本語を<br>一歩ずつ。</div><div class='hero-thai'>เรียนภาษาญี่ปุ่นทีละขั้น ฝึกให้เข้าใจและนำไปใช้ได้จริง</div></div>", unsafe_allow_html=True)
    st.markdown("### เส้นทางการเรียน")
    stages = [
        ("01", "ตัวอักษร", "ฮิรางานะ • คาตาคานะ • เสียงขุ่น • เสียงควบ"),
        ("02", "คำศัพท์และคันจิ", "จำคำ อ่านออก เข้าใจความหมาย และใช้ในประโยค"),
        ("03", "ไวยากรณ์", "โครงสร้างประโยค อนุภาค และรูปกริยา"),
        ("04", "อ่านและฟัง", "ฝึกจับใจความจากข้อความและบทสนทนา"),
        ("05", "พูดและเขียน", "ฝึกพูดตาม แต่งประโยค และทบทวนคำตอบ"),
        ("06", "สอบจำลอง JLPT", "ฝึกโจทย์แบบเลือกตอบ พร้อมเฉลยและสรุปคะแนน"),
    ]
    for num, title, desc in stages:
        st.markdown(f"<div class='stage'><div class='stage-num'>{num}</div><div><b>{title}</b><div class='muted'>{desc}</div></div></div>", unsafe_allow_html=True)
    st.markdown("### แนะนำให้เริ่มวันนี้")
    st.info(f"ระดับที่เลือกอยู่: **{level} — {LEVEL_NAMES[level]}**\n\nเริ่มจากหน้าตัวอักษรหากยังอ่านฮิรางานะไม่ได้ จากนั้นเรียนคำศัพท์และไวยากรณ์ระดับ {level} แล้วทำข้อสอบเพื่อวัดผล")
    st.caption("แอปบันทึกความก้าวหน้าไว้ในไฟล์ progress.json บนเครื่องที่รันแอป")


def render_curriculum(level: str) -> None:
    section_header("แผนการเรียน", "เลือกเรียนตามลำดับ หรือเปลี่ยนระดับตามความพร้อมของตนเอง")
    st.markdown("### เรียนตามลำดับแนะนำ")
    plan = [
        ("พื้นฐานก่อน JLPT", "ฮิรางานะ 46 ตัว → คาตาคานะ 46 ตัว → เสียงขุ่น/เสียงกึ่งขุ่น → เสียงควบ → ตัวเล็ก っ และเสียงยาว"),
        ("N5", "ประโยคพื้นฐาน • คำศัพท์ชีวิตประจำวัน • คำช่วย は/が/を/に/で/へ • กริยารูป ます/ません/ました • อ่านข้อความสั้น"),
        ("N4", "รูปธรรมดา • รูป て/ない/た • ประสบการณ์ • ความตั้งใจ/เหตุผล • บทสนทนาและประกาศสั้น"),
        ("N3", "ไวยากรณ์ระดับกลาง • คำเชื่อม • สำนวนตามบริบท • อ่านบทความสั้นถึงกลาง • ฟังบทสนทนาธรรมชาติ"),
        ("N2", "คำศัพท์เชิงนามธรรม • รูปไวยากรณ์หลากหลาย • อ่านบทความยาวและจับจุดยืนผู้เขียน • ฟังข่าว/การประชุม"),
        ("N1", "สำนวนและภาษาทางการ • ความหมายแฝง • อ่านบทความซับซ้อน • แยกข้อเท็จจริงกับความเห็น • ฟังประเด็นที่พูดโดยนัย"),
    ]
    for title, desc in plan:
        with st.expander(title, expanded=(title == level or title == "พื้นฐานก่อน JLPT")):
            st.write(desc)
    st.markdown("### ตารางเวลาข้อสอบ JLPT")
    st.caption("ใช้เป็นแนวทางวางแผนฝึกจับเวลา ตามเวลาสอบที่ประกาศในแนวทาง JLPT")
    rows = []
    for lv, sections in JLPT_TIME.items():
        rows.append({"ระดับ": lv, "เวลาสอบ": " • ".join(f"{name} {mins} นาที" for name, mins in sections)})
    st.dataframe(rows, use_container_width=True, hide_index=True)
    st.markdown("แหล่งข้อมูล: [โครงสร้างข้อสอบ JLPT อย่างเป็นทางการ](https://www.jlpt.jp/e/guideline/testsections.html)")


def render_kana() -> None:
    section_header("ฝึกตัวอักษรญี่ปุ่น", "เริ่มจากฮิรางานะและคาตาคานะ ซึ่งเป็นพื้นฐานของการอ่านภาษาญี่ปุ่น")
    script = st.segmented_control("เลือกชุดตัวอักษร", ["ฮิรางานะ", "คาตาคานะ"], default="ฮิรางานะ")
    rows = KANA_ROWS if script == "ฮิรางานะ" else KATA_ROWS
    st.markdown("#### ตารางตัวอักษรพื้นฐาน")
    header = ["a","i","u","e","o"]
    grid = []
    for ri, row in enumerate(rows):
        row_data = {"แถว": ["あ","か","さ","た","な","は","ま","や","ら","わ","ん"][ri]}
        for j, col in enumerate(header):
            row_data[col] = row[j] if row[j] else "—"
        grid.append(row_data)
    st.dataframe(grid, use_container_width=True, hide_index=True)
    st.caption("หมายเหตุ: ตารางนี้แสดงตัวอักษรพื้นฐาน 46 ตัว โดยคอลัมน์ว่างคือเสียงที่ไม่มีในแถวนั้น")
    with st.expander("เสียงขุ่นและเสียงกึ่งขุ่น (ตัวอย่าง)"):
        st.markdown("**เสียงขุ่น (゛)**: が ga, ぎ gi, ぐ gu, げ ge, ご go • ざ za, じ ji, ず zu, ぜ ze, ぞ zo • だ da, ぢ ji, づ zu, で de, ど do • ば ba, び bi, ぶ bu, べ be, ぼ bo")
        st.markdown("**เสียงกึ่งขุ่น (゜)**: ぱ pa, pi, pu, pe, po")
        st.markdown("**เสียงควบ**: きゃ kya • しゅ shu • ちょ cho • にゃ nya • りょ ryo")
        st.markdown("**เสียงตัวเล็ก っ**: がっこう (gakkou) มีการหยุดเสียงสั้นก่อนพยัญชนะซ้ำ")
    st.markdown("### แบบฝึกจำเสียง")
    kana_items = []
    for row, romas in zip(rows, ROMAJI_ROWS):
        for char, roma in zip(row, romas):
            if char and roma:
                kana_items.append((char, roma))
    if ("kana_question" not in st.session_state or st.session_state.get("kana_script") != script
            or st.button("สุ่มตัวอักษรใหม่", key="new_kana")):
        st.session_state.kana_question = random.choice(kana_items)
        st.session_state.kana_script = script
        st.session_state.pop("kana_answer", None)
    target, correct = st.session_state.kana_question
    st.markdown(f"<div class='kana-card'>{target}</div>", unsafe_allow_html=True)
    choices = [correct] + random.sample([r for _, r in kana_items if r != correct], 3)
    random.shuffle(choices)
    answer = st.radio("ตัวอักษรนี้อ่านว่าอย่างไร", choices, index=None, key="kana_answer")
    if st.button("ตรวจคำตอบ", key="check_kana"):
        if answer is None:
            st.warning("เลือกคำตอบก่อนนะ")
        elif answer == correct:
            st.success(f"ถูกต้อง! {target} อ่านว่า {correct}")
            key = f"{script}|{target}|{correct}"
            if key not in st.session_state.progress["learned_kana"]:
                st.session_state.progress["learned_kana"].append(key)
                save_progress()
            mark_study()
        else:
            st.error(f"ยังไม่ถูก คำตอบคือ {correct}")


def render_vocab(level: str) -> None:
    section_header("คลังคำศัพท์", "เรียนรู้คำศัพท์พร้อมคำอ่าน ความหมาย ตัวอย่างประโยค และระบบทบทวน")
    level_options = LEVELS
    chosen = st.selectbox("เลือกระดับคำศัพท์", level_options, index=LEVELS.index(level), key="vocab_level")
    words = get_level_data(VOCAB, chosen)
    search = st.text_input("ค้นหาคำศัพท์ (ญี่ปุ่น / คำอ่าน / ความหมายไทย)", placeholder="เช่น 学校 หรือ โรงเรียน")
    if search:
        words = [w for w in words if search.lower() in " ".join(w.values()).lower()]
    st.caption(f"แสดง {len(words)} คำ จากชุดตัวอย่างระดับ {chosen}")
    for i, item in enumerate(words):
        code = f"{chosen}|{item['kanji']}|{item['kana']}"
        learned = code in st.session_state.progress["learned_vocab"]
        with st.container(border=True):
            left, right = st.columns([4, 1])
            with left:
                st.markdown(f"<div class='jp-word'>{item['kanji']}</div><div class='reading'>{item['kana']}　·　{item['romaji']}</div><div class='meaning'>{item['meaning']}</div>", unsafe_allow_html=True)
                st.write(f"**ตัวอย่าง:** {item['example']}")
                st.caption(item["translation"])
                speech_player(item["example"], "ฟังตัวอย่างประโยค")
            with right:
                st.checkbox("เรียนแล้ว", value=learned, key=f"learn_{chosen}_{i}", on_change=update_vocab_status, args=(item, chosen, not learned))
                if st.button("ทบทวน", key=f"review_{chosen}_{i}"):
                    if code not in st.session_state.progress["review_vocab"]:
                        st.session_state.progress["review_vocab"].append(code)
                    save_progress()
                    st.toast("เพิ่มลงรายการทบทวนแล้ว")


def render_grammar(level: str) -> None:
    section_header("ไวยากรณ์", "ทำความเข้าใจรูปประโยค พร้อมตัวอย่างและแบบฝึกหัดตรวจความเข้าใจ")
    chosen = st.selectbox("เลือกระดับไวยากรณ์", LEVELS, index=LEVELS.index(level), key="grammar_level")
    items = get_level_data(GRAMMAR, chosen)
    for i, item in enumerate(items):
        with st.expander(f"{item['pattern']} — {item['meaning']}", expanded=(i == 0)):
            st.write(item["explanation"])
            st.markdown(f"**ตัวอย่าง:** {item['example']}")
            st.caption(item["translation"])
            speech_player(item["example"], "ฟังตัวอย่าง")
            answer = quiz_card(item["question"], item["choices"], f"grammar_{chosen}_{i}")
            if st.button("ตรวจข้อนี้", key=f"grammar_check_{chosen}_{i}"):
                if answer is None:
                    st.warning("เลือกคำตอบก่อน")
                elif answer == item["answer"]:
                    st.success("ถูกต้อง! " + item["why"])
                    mark_study()
                else:
                    st.error(f"คำตอบที่ถูกคือ {item['answer']} — {item['why']}")


def render_reading(level: str) -> None:
    section_header("ฝึกอ่านจับใจความ", "อ่านบทความญี่ปุ่น ฝึกหาคำสำคัญและสรุปสิ่งที่ผู้เขียนต้องการสื่อ")
    chosen = st.selectbox("เลือกระดับบทอ่าน", LEVELS, index=LEVELS.index(level), key="reading_level")
    passage = READING[chosen][0]
    st.markdown(f"### {passage['title']}")
    st.markdown(f"<div class='reading-paper'>{passage['text']}</div>", unsafe_allow_html=True)
    speech_player(passage["text"], "ฟังบทอ่าน")
    with st.expander("ดูคำแปลภาษาไทย"):
        st.write(passage["translation"])
    ans = quiz_card(passage["question"], passage["choices"], f"reading_{chosen}")
    if st.button("ตรวจคำตอบ", key=f"reading_check_{chosen}"):
        if ans is None:
            st.warning("เลือกคำตอบก่อน")
        elif ans == passage["answer"]:
            st.success("ถูกต้อง! " + passage["why"])
            mark_study()
        else:
            st.error(f"คำตอบที่ถูกคือ {passage['answer']} — {passage['why']}")


def render_listening(level: str) -> None:
    section_header("ฝึกฟัง", "ฟังประโยคภาษาญี่ปุ่นจากเสียงอ่านของเบราว์เซอร์ แล้วตอบคำถามจับใจความ")
    st.info("เสียงอ่านใช้ระบบ Text-to-Speech ของเบราว์เซอร์และเสียงภาษาญี่ปุ่นที่ติดตั้งในอุปกรณ์ เสียงอาจแตกต่างกันตามเครื่อง")
    chosen = st.selectbox("เลือกระดับการฟัง", LEVELS, index=LEVELS.index(level), key="listening_level")
    item = LISTENING[chosen][0]
    st.markdown("### บทสนทนา")
    st.markdown(f"<div class='reading-paper'>{item['sentence']}</div>", unsafe_allow_html=True)
    speech_player(item["sentence"], "เล่นบทสนทนา")
    if st.toggle("แสดงคำแปล", key=f"listen_translation_{chosen}"):
        st.caption(item["translation"])
    ans = quiz_card(item["question"], item["choices"], f"listening_{chosen}")
    if st.button("ตรวจคำตอบ", key=f"listening_check_{chosen}"):
        if ans is None:
            st.warning("เลือกคำตอบก่อน")
        elif ans == item["answer"]:
            st.success("ถูกต้อง! " + item["why"])
            mark_study()
        else:
            st.error(f"คำตอบที่ถูกคือ {item['answer']} — {item['why']}")


def render_speaking_writing(level: str) -> None:
    section_header("ฝึกพูดและเขียน", "ฝึกใช้ภาษาญี่ปุ่นจริงเพิ่มเติมจากการเตรียมสอบ JLPT")
    prompts = {
        "N5": ("自己紹介をしてください。", "กรุณาแนะนำตัวเอง", "はじめまして。私は＿＿です。タイ人です。よろしくお願いします。"),
        "N4": ("週末、何をしたいですか。", "วันหยุดสุดสัปดาห์อยากทำอะไร", "週末は友達と映画を見に行きたいです。"),
        "N3": ("日本語を勉強する理由を説明してください。", "อธิบายเหตุผลที่เรียนภาษาญี่ปุ่น", "日本の文化に興味があり、将来仕事で使いたいからです。"),
        "N2": ("オンライン学習の良い点と問題点について話してください。", "พูดถึงข้อดีและปัญหาของการเรียนออนไลน์", "オンライン学習は時間を有効に使えますが、自分で計画を立てる必要があります。"),
        "N1": ("技術の発展が社会に与える影響について、自分の考えを述べてください。", "แสดงความคิดเห็นเกี่ยวกับผลกระทบที่ความก้าวหน้าทางเทคโนโลยีมีต่อสังคม", "技術の発展は利便性を高める一方、情報格差などの課題も生み出すため、幅広い視点から考える必要があります。"),
    }
    jp, th, sample = prompts[level]
    st.markdown(f"### หัวข้อฝึกพูด — {level}")
    st.markdown(f"<div class='prompt-card'><div class='jp-word'>{jp}</div><div class='muted'>{th}</div></div>", unsafe_allow_html=True)
    speech_player(jp, "ฟังหัวข้อฝึกพูด")
    st.write("1. ฟังหัวข้อและลองพูดตอบเป็นภาษาญี่ปุ่น 2–5 ประโยค")
    st.write("2. กดฟังตัวอย่าง แล้วเปรียบเทียบโครงสร้างประโยคของตนเอง")
    speech_player(sample, "ฟังตัวอย่างคำตอบ")
    st.markdown("### ฝึกเขียน")
    user_text = st.text_area("ลองพิมพ์คำตอบภาษาญี่ปุ่นของคุณ", height=120, placeholder="พิมพ์คำตอบภาษาญี่ปุ่นที่นี่…")
    if st.button("บันทึกคำตอบสำหรับทบทวน", key="save_writing"):
        if not user_text.strip():
            st.warning("พิมพ์คำตอบก่อนบันทึก")
        else:
            st.session_state.setdefault("writing_notes", [])
            st.session_state.writing_notes.append({"level": level, "prompt": jp, "answer": user_text, "time": datetime.now().strftime("%Y-%m-%d %H:%M")})
            st.success("บันทึกไว้ในหน้านี้แล้ว (เมื่อปิดแอป ข้อมูลส่วนนี้จะไม่ถูกเก็บถาวร)")
    with st.expander("ดูตัวอย่างคำตอบ"):
        st.write(sample)
    st.caption("ข้อสังเกต: JLPT วัดความรู้ภาษา การอ่าน และการฟัง ไม่ได้มีข้อสอบพูดหรือเขียนโดยตรง การฝึกส่วนนี้จึงเป็นส่วนเสริมเพื่อใช้งานจริง")


def build_exam(level: str, count: int = 10) -> list[dict[str, Any]]:
    qs: list[dict[str, Any]] = []
    words = VOCAB[level]
    grammar = GRAMMAR[level]
    passage = READING[level][0]
    listening = LISTENING[level][0]
    for item in random.sample(words, min(4, len(words))):
        distractors = random.sample([w["meaning"] for w in words if w["meaning"] != item["meaning"]], 3)
        opts = distractors + [item["meaning"]]
        random.shuffle(opts)
        qs.append({"section":"คำศัพท์", "question":f"คำว่า「{item['kanji']}（{item['kana']}）」มีความหมายว่าอย่างไร", "choices":opts, "answer":item["meaning"], "why":f"{item['kanji']} อ่านว่า {item['kana']} หมายถึง {item['meaning']}"})
    for item in random.sample(grammar, min(4, len(grammar))):
        qs.append({"section":"ไวยากรณ์", "question":item["question"], "choices":item["choices"], "answer":item["answer"], "why":item["why"]})
    qs.append({"section":"การอ่าน", "question":passage["question"] + "\n\nบทอ่าน: " + passage["text"], "choices":passage["choices"], "answer":passage["answer"], "why":passage["why"]})
    qs.append({"section":"การฟัง", "question":listening["question"] + "\n\nบทสนทนา: " + listening["sentence"], "choices":listening["choices"], "answer":listening["answer"], "why":listening["why"], "audio":listening["sentence"]})
    random.shuffle(qs)
    return qs[:count]


def render_exam(level: str) -> None:
    section_header("สนามสอบจำลอง JLPT", "ฝึกทำข้อสอบแบบเลือกตอบ ตรวจคะแนน และอ่านคำอธิบายหลังส่งคำตอบ")
    chosen = st.selectbox("เลือกระดับสอบ", LEVELS, index=LEVELS.index(level), key="exam_level")
    st.markdown(f"**ระดับ {chosen}:** {LEVEL_NAMES[chosen]}")
    st.caption("ชุดข้อสอบในแอปเป็นข้อฝึกที่สร้างขึ้นเพื่อการเรียนรู้ ไม่ใช่ข้อสอบจริงหรือข้อสอบทางการของ JLPT")
    if st.button("เริ่มทำข้อสอบชุดใหม่", type="primary", key="start_exam"):
        st.session_state.exam_questions = build_exam(chosen)
        st.session_state.exam_id = st.session_state.get("exam_id", 0) + 1
        st.session_state.exam_level_active = chosen
        st.session_state.exam_submitted = False
        st.session_state.exam_saved = False
        st.session_state.exam_answers = {}
    if "exam_questions" not in st.session_state or st.session_state.get("exam_level_active") != chosen:
        st.info("กดปุ่ม **เริ่มทำข้อสอบชุดใหม่** เพื่อสร้างชุดคำถาม")
        return
    questions = st.session_state.exam_questions
    if not st.session_state.get("exam_submitted", False):
        st.progress(0.0, text=f"จำนวน {len(questions)} ข้อ")
        for i, q in enumerate(questions):
            st.markdown(f"**ข้อ {i+1}. [{q['section']}]** {q['question']}")
            if q.get("audio"):
                speech_player(q["audio"], "ฟังบทสนทนาของข้อนี้")
            choice = st.radio("เลือกคำตอบ", q["choices"], index=None, key=f"exam_ans_{st.session_state.exam_id}_{i}", label_visibility="collapsed")
            st.session_state.exam_answers[i] = choice
            st.divider()
        if st.button("ส่งคำตอบและตรวจคะแนน", type="primary", key="submit_exam"):
            unanswered = [i+1 for i in range(len(questions)) if not st.session_state.exam_answers.get(i)]
            if unanswered:
                st.warning("ยังไม่ได้ตอบข้อ: " + ", ".join(map(str, unanswered)))
            else:
                st.session_state.exam_submitted = True
                mark_study()
                st.rerun()
    else:
        correct = sum(1 for i, q in enumerate(questions) if st.session_state.exam_answers.get(i) == q["answer"])
        percent = round(correct / len(questions) * 100)
        st.markdown(f"<div class='score-card'><div class='score-number'>{percent}%</div><div>ทำถูก {correct} จาก {len(questions)} ข้อ</div></div>", unsafe_allow_html=True)
        if percent >= 80:
            st.success("ทำได้ดีมาก! ลองทบทวนข้อที่ผิดและฝึกระดับถัดไป")
        elif percent >= 60:
            st.info("พื้นฐานเริ่มแน่นแล้ว ทบทวนคำอธิบายและลองทำอีกชุด")
        else:
            st.warning("ลองกลับไปทบทวนบทเรียน แล้วทำข้อสอบชุดใหม่อีกครั้ง")
        for i, q in enumerate(questions):
            user_ans = st.session_state.exam_answers.get(i)
            ok = user_ans == q["answer"]
            with st.expander(f"ข้อ {i+1} — {'ถูก' if ok else 'ควรทบทวน'}", expanded=not ok):
                st.write(q["question"])
                st.write(f"คำตอบของคุณ: **{user_ans}**")
                st.write(f"คำตอบที่ถูก: **{q['answer']}**")
                st.caption(q["why"])
        if not st.session_state.get("exam_saved", False):
            st.session_state.progress["quiz_history"].append({"date": datetime.now().strftime("%Y-%m-%d %H:%M"), "level": chosen, "correct": correct, "total": len(questions), "percent": percent})
            st.session_state.exam_saved = True
            save_progress()
        if st.button("ทำข้อสอบชุดใหม่", key="new_after_result"):
            st.session_state.exam_questions = build_exam(chosen)
            st.session_state.exam_id = st.session_state.get("exam_id", 0) + 1
            st.session_state.exam_submitted = False
            st.session_state.exam_saved = False
            st.session_state.exam_answers = {}
            st.rerun()


def render_progress() -> None:
    section_header("ความก้าวหน้าของฉัน", "ติดตามการเรียน คำศัพท์ที่จำได้ และผลการทำข้อสอบ")
    progress = st.session_state.progress
    total_vocab = sum(len(v) for v in VOCAB.values())
    learned = len(progress["learned_vocab"])
    col1, col2, col3 = st.columns(3)
    col1.metric("คำศัพท์ที่ทำเครื่องหมายแล้ว", f"{learned}/{total_vocab}")
    col2.metric("ตัวอักษรที่ฝึกแล้ว", len(progress["learned_kana"]))
    col3.metric("ชุดข้อสอบที่ทำ", len(progress["quiz_history"]))
    st.markdown("### ประวัติการทำข้อสอบ")
    if progress["quiz_history"]:
        history = [{"วันที่": h["date"], "ระดับ": h["level"], "คะแนน": f"{h['correct']}/{h['total']}", "เปอร์เซ็นต์": f"{h['percent']}%"} for h in progress["quiz_history"][-20:][::-1]]
        st.dataframe(history, use_container_width=True, hide_index=True)
    else:
        st.info("ยังไม่มีผลสอบ ลองทำแบบทดสอบในหน้าสนามสอบจำลอง")
    st.markdown("### คำศัพท์ที่ต้องทบทวน")
    if progress["review_vocab"]:
        for code in progress["review_vocab"]:
            try:
                lv, kanji, kana = code.split("|", 2)
                match = next(w for w in VOCAB[lv] if w["kanji"] == kanji and w["kana"] == kana)
                st.write(f"**{kanji}（{kana}）** — {match['meaning']} ({lv})")
            except Exception:
                pass
    else:
        st.caption("ยังไม่มีคำศัพท์ในรายการทบทวน ไปที่หน้าคลังคำศัพท์แล้วกดปุ่ม ‘ทบทวน’ ได้เลย")
    st.markdown("### จัดการข้อมูล")
    st.caption("ข้อมูลความก้าวหน้าเก็บอยู่ในไฟล์ progress.json ภายในโฟลเดอร์แอป")
    if st.button("ล้างข้อมูลความก้าวหน้าทั้งหมด", type="secondary"):
        st.session_state.confirm_reset = True
    if st.session_state.get("confirm_reset"):
        st.warning("ยืนยันการลบประวัติการเรียนและคะแนนทั้งหมดหรือไม่")
        a, b = st.columns(2)
        if a.button("ยืนยันลบ", type="primary"):
            st.session_state.progress = {"learned_vocab": [], "learned_kana": [], "quiz_history": [], "study_days": [], "review_vocab": []}
            save_progress()
            st.session_state.confirm_reset = False
            st.rerun()
        if b.button("ยกเลิก"):
            st.session_state.confirm_reset = False
            st.rerun()


def main() -> None:
    st.set_page_config(page_title="Japanese Learning Studio", page_icon="🇯🇵", layout="wide", initial_sidebar_state="expanded")
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Prompt:wght@300;400;500;600;700&family=Noto+Sans+JP:wght@400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Prompt','Noto Sans JP',sans-serif; }
    .block-container { max-width: 1180px; padding-top: 1.4rem; padding-bottom: 3rem; }
    [data-testid="stSidebar"] { background: #f4f6fb; }
    .section-title { font-size: 1.75rem; font-weight: 700; color:#172b4d; margin-bottom:3px; }
    .section-subtitle { color:#64748b; margin-bottom:1.2rem; font-size:.96rem; }
    .hero-card { background:linear-gradient(120deg,#172b4d,#345b8e); border-radius:22px; padding:28px 32px; color:white; margin: 18px 0 25px; min-height:210px; }
    .hero-kicker { letter-spacing:3px; font-size:11px; opacity:.75; }
    .hero-title { font-family:'Noto Sans JP',sans-serif; font-size: clamp(34px,5vw,58px); font-weight:700; line-height:1.18; margin:12px 0; }
    .hero-thai { opacity:.9; font-size:16px; }
    .stage { display:flex; gap:16px; align-items:center; padding:13px 16px; border:1px solid #e6eaf1; border-radius:14px; margin:9px 0; background:white; }
    .stage-num { background:#eaf0fb; color:#294a79; width:42px; height:42px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-weight:700; flex-shrink:0; }
    .muted { color:#64748b; font-size:13px; margin-top:3px; }
    .jp-word { font-family:'Noto Sans JP',sans-serif; font-size:29px; font-weight:600; color:#172b4d; line-height:1.4; }
    .reading { font-family:'Noto Sans JP',sans-serif; color:#55739b; font-size:14px; margin:2px 0 6px; }
    .meaning { font-size:17px; font-weight:600; margin-bottom:7px; }
    .kana-card { font-family:'Noto Sans JP',sans-serif; font-size:70px; text-align:center; color:#172b4d; background:#f1f5fb; border:1px solid #dce5f2; padding:18px; border-radius:18px; margin:10px auto; max-width:300px; }
    .reading-paper { background:#fbfcff; border:1px solid #e5eaf2; border-radius:14px; padding:20px; font-family:'Noto Sans JP',sans-serif; font-size:20px; line-height:2; color:#172b4d; white-space:pre-wrap; }
    .prompt-card { border-radius:15px; border:1px solid #dfe7f2; background:#f8faff; padding:18px 20px; margin:10px 0; }
    .score-card { background:#edf5ff; border:1px solid #d3e4fa; border-radius:18px; padding:20px; text-align:center; margin:10px 0 20px; color:#173d6e; }
    .score-number { font-size:46px; font-weight:700; }
    div[data-testid="stMetric"] { background:white; border:1px solid #e7ebf2; padding:12px 15px; border-radius:14px; }
    .stButton>button { border-radius:10px; }
    @media(max-width:700px) { .block-container{padding-left:1rem;padding-right:1rem;} .hero-card{padding:22px;} .jp-word{font-size:25px;} }
    </style>
    """, unsafe_allow_html=True)
    if "progress" not in st.session_state:
        st.session_state.progress = load_progress()
    with st.sidebar:
        st.markdown("# 🇯🇵 日本語 Studio")
        st.caption("Japanese Learning Studio")
        level = st.selectbox("ระดับที่กำลังเรียน", LEVELS, index=0, key="global_level")
        st.caption(LEVEL_NAMES[level])
        st.divider()
        page = st.radio("เมนูการเรียน", [
            "หน้าหลัก", "แผนการเรียน", "ตัวอักษร", "คำศัพท์", "ไวยากรณ์", "ฝึกอ่าน", "ฝึกฟัง", "ฝึกพูดและเขียน", "สนามสอบจำลอง", "ความก้าวหน้า"
        ], label_visibility="collapsed")
        st.divider()
        st.markdown("<div style='font-size:12px;color:#64748b'>เรียนวันละนิด แต่ฝึกอย่างสม่ำเสมอ ✨</div>", unsafe_allow_html=True)
    if page == "หน้าหลัก": render_home(level)
    elif page == "แผนการเรียน": render_curriculum(level)
    elif page == "ตัวอักษร": render_kana()
    elif page == "คำศัพท์": render_vocab(level)
    elif page == "ไวยากรณ์": render_grammar(level)
    elif page == "ฝึกอ่าน": render_reading(level)
    elif page == "ฝึกฟัง": render_listening(level)
    elif page == "ฝึกพูดและเขียน": render_speaking_writing(level)
    elif page == "สนามสอบจำลอง": render_exam(level)
    elif page == "ความก้าวหน้า": render_progress()
    st.markdown("<hr style='margin-top:35px;border:0;border-top:1px solid #e8edf4'>", unsafe_allow_html=True)
    st.caption("Japanese Learning Studio • เนื้อหาตัวอย่างเพื่อการฝึกภาษา ไม่ใช่เอกสารหรือข้อสอบทางการ JLPT")


if __name__ == "__main__":
    main()
