#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
한남동 디자인 산책 — 오픈 맵 번들 생성기
  python3 build_map.py   →  index.html · hannam-design-walk.geojson

값의 출처는 ../CV_OSM_Foursquare_Pack.md 의 '사실 확인표'와 같습니다.
영업시간은 2026-12-16 확인 기준이며, 바뀌면 이 파일의 STOPS만 고쳐 다시 실행하면 됩니다.
"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ["ko", "en", "ja", "zh"]
HTML_LANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hant"}

SHARE_IMG = "https://collection-voyageuse.com/web/upload/share-image-1-d57ac3e7544ea1e6d7c4267c233eddc2.jpg"
CV_SITE = "https://collection-voyageuse.com/"
CV_INSTA = "https://www.instagram.com/collection_voyageuse/"
CV_TRIP = "https://www.tripadvisor.com/34882528"
CV_PHONE = "+82-70-7755-1775"
CV_PLACE_ID = "ChIJu4-D0WyjfDURHAvXMka5k3s"
CV_REVIEW = f"https://search.google.com/local/writereview?placeid={CV_PLACE_ID}"
CV_MAPS = f"https://www.google.com/maps/search/?api=1&query=Collection+Voyageuse&query_place_id={CV_PLACE_ID}"
SITE_URL = "https://studiohjrk.github.io/hannam-design-walk/"
GUIDE_URL = SITE_URL + "guide.html"

PRESS = [
    ("Architectural Digest", "https://www.architecturaldigest.com/story/hye-jin-ris-kim-seoul-home-and-studio"),
    ("Tatler Asia", "https://www.tatlerasia.com/homes/home-tours/home-tour-hye-jin-ris-kim-seoul-home-studio-hjrk"),
    ("T Magazine · The New York Times", "https://www.nytimes.com/2026/11/11/t-magazine/holiday-gift-guide-advice.html"),
]

ROUTE_URL = (
    "https://www.google.com/maps/dir/?api=1"
    "&origin=Hangangjin+Station+Exit+2%2C+Seoul"
    "&destination=Collection+Voyageuse%2C+31+Hannam-daero+42-gil%2C+Yongsan-gu%2C+Seoul"
    "&waypoints=Archivist+Hannam%7CNothing+Written%7CRECTO%7CSCHO%7CForget+Me+Not+Sweets"
    "&travelmode=walking"
)

# ── 스팟 데이터 ───────────────────────────────────────────────────────────────
STOPS = [
    dict(
        num="01", lat=37.543968, lon=127.002987,
        name=dict(ko="아키비스트 한남", en="Archivist Hannam", ja="アーキビスト漢南", zh="Archivist 漢南"),
        cat=dict(ko="카페 · 로스터리", en="Café · roastery", ja="カフェ・ロースタリー", zh="咖啡館・烘豆"),
        desc=dict(
            ko="42길 끝, 낮은 건물 1층의 로스터리 카페. 창가에 앉아 아인슈페너 한 잔으로 걷기를 시작합니다.",
            en="A roastery café on the ground floor at the quiet end of 42-gil. Start with an Einspänner by the window.",
            ja="42ギルの奥、低い建物の1階にあるロースタリーカフェ。窓際でアインシュペナーを一杯。",
            zh="42街底端、低矮建築一樓的烘豆咖啡館。先在窗邊點一杯維也納咖啡（Einspänner）再上路。",
        ),
        addr=dict(ko="한남대로42길 41, 1층", en="41 Hannam-daero 42-gil, 1F", ja="漢南大路42ギル41, 1階", zh="漢南大路42街41號1樓"),
        hours=dict(ko="09:00–19:00 (주말 10:00 개점, 변동 있음)", en="09:00–19:00 (from 10:00 at weekends; varies)",
                   ja="09:00–19:00（週末は10:00開店・変動あり）", zh="09:00–19:00（週末10:00開門，可能調整）"),
        phone="02-794-7904",
        links=[("Instagram @archivistcoffee", "https://www.instagram.com/archivistcoffee/")],
        maps="https://www.google.com/maps/search/?api=1&query=Archivist%20Hannam%2041%20Hannam-daero%2042-gil",
        place="Archivist Hannam", addr_ld=("41 Hannam-daero 42-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
    dict(
        num="02", lat=37.542560, lon=127.003740,
        name=dict(ko="낫띵리튼 한남", en="Nothing Written", ja="ナッシング・リトゥン", zh="Nothing Written"),
        cat=dict(ko="의류 · 패션", en="Clothing", ja="服・ファッション", zh="服飾"),
        desc=dict(
            ko="집을 닮은 쇼룸. 옷을 고르다 1층 카페 코너에서 한 번 쉬어 갑니다. 월요일은 쉽니다.",
            en="A showroom that feels like a house, with a café corner on the ground floor for a pause. Closed Mondays.",
            ja="家のようなショールーム。服を選んだら1階のカフェコーナーでひと休み。月曜定休。",
            zh="像住家一樣的展示間，一樓有咖啡角落可以歇腳。週一公休。",
        ),
        addr=dict(ko="한남대로40길 14-5", en="14-5 Hannam-daero 40-gil", ja="漢南大路40ギル14-5", zh="漢南大路40街14-5"),
        hours=dict(ko="화–일 11:00–20:00 (월 휴무) · 카페 코너 11:00–19:00", en="Tue–Sun 11:00–20:00 (closed Mon) · café corner 11:00–19:00",
                   ja="火–日 11:00–20:00（月休）・カフェコーナー 11:00–19:00", zh="週二–週日 11:00–20:00（週一休）・咖啡角落 11:00–19:00"),
        phone="0507-1352-9877",
        links=[("nothing-written.com", "https://www.nothing-written.com/"), ("Instagram @nothingwritten.kr", "https://www.instagram.com/nothingwritten.kr/")],
        maps="https://www.google.com/maps/search/?api=1&query=Nothing%20Written%2014-5%20Hannam-daero%2040-gil",
        place="Nothing Written", addr_ld=("14-5 Hannam-daero 40-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
    dict(
        num="03", lat=37.542283, lon=127.003263,
        name=dict(ko="렉토", en="RECTO", ja="レクト", zh="RECTO"),
        cat=dict(ko="의류 · 패션", en="Clothing", ja="服・ファッション", zh="服飾"),
        desc=dict(
            ko="중정을 둘러싼 두 개의 층. 옷보다 공간을 먼저 보게 되는 곳입니다.",
            en="Two floors wrapped around a courtyard. You end up looking at the space before the clothes.",
            ja="中庭を囲む2フロア。服より先に、空間に見入ってしまう場所。",
            zh="圍繞中庭的兩層樓。常常先看空間，才看衣服。",
        ),
        addr=dict(ko="한남대로40길 8", en="8 Hannam-daero 40-gil", ja="漢南大路40ギル8", zh="漢南大路40街8號"),
        hours=dict(ko="매일 11:00–20:00", en="Daily 11:00–20:00", ja="毎日 11:00–20:00", zh="每日 11:00–20:00"),
        phone="02-790-0798",
        links=[("recto.co", "https://recto.co/"), ("Instagram @recto_official", "https://www.instagram.com/recto_official/")],
        maps="https://www.google.com/maps/search/?api=1&query=RECTO%208%20Hannam-daero%2040-gil",
        place="RECTO", addr_ld=("8 Hannam-daero 40-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
    dict(
        num="04", lat=37.543086, lon=127.002758,
        name=dict(ko="scho", en="SCHO", ja="SCHO（ショー）", zh="SCHO"),
        cat=dict(ko="주얼리 · 아틀리에", en="Jewellery · atelier", ja="ジュエリー・アトリエ", zh="珠寶・工作室"),
        desc=dict(
            ko="은과 진주, 원석을 다루는 작은 주얼리 아틀리에. 오후 두 시에 문을 열고 일요일은 쉽니다. 안쪽에는 카페 '더 룸'이 있습니다.",
            en="A small jewellery atelier working in silver, pearl and stone. Opens at two, closed Sundays; the café The Room sits behind it.",
            ja="シルバーとパール、天然石の小さなアトリエ。14時オープン、日曜定休。奥にはカフェ「The Room」。",
            zh="處理銀、珍珠與天然石的小型珠寶工作室。下午兩點開門，週日休息；後方是咖啡館 The Room。",
        ),
        addr=dict(ko="한남대로42가길 4, 1층", en="4 Hannam-daero 42ga-gil, 1F", ja="漢南大路42ガギル4, 1階", zh="漢南大路42ga街4號1樓"),
        hours=dict(ko="월–토 14:00–19:00 (일 휴무)", en="Mon–Sat 14:00–19:00 (closed Sun)", ja="月–土 14:00–19:00（日休）", zh="週一–週六 14:00–19:00（週日休）"),
        phone="010-7475-7188",
        links=[("schostudio.com", "https://schostudio.com/"), ("Instagram @schojewelry", "https://www.instagram.com/schojewelry/")],
        maps="https://www.google.com/maps/search/?api=1&query=SCHO%204%20Hannam-daero%2042ga-gil",
        place="SCHO", addr_ld=("4 Hannam-daero 42ga-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
    dict(
        num="05", lat=37.542905, lon=127.003463,
        name=dict(ko="포겟미낫 스위츠", en="Forget Me Not Sweets", ja="フォーゲットミーノット・スイーツ", zh="Forget Me Not Sweets"),
        cat=dict(ko="디저트 · 카페", en="Dessert café", ja="デザートカフェ", zh="甜點咖啡"),
        desc=dict(
            ko="40길 지하 1층의 디저트 카페. 일본식 푸딩과 케이크로 잠깐 앉았다 갑니다.",
            en="A dessert café one floor below 40-gil: Japanese-style pudding and cake, and a chair to sit down in.",
            ja="40ギルの地下1階にあるデザートカフェ。日本のプリンとケーキでひと休み。",
            zh="40街地下一樓的甜點咖啡館。日式布丁與蛋糕，適合坐下休息。",
        ),
        addr=dict(ko="한남대로40길 22, 지1층", en="B1, 22 Hannam-daero 40-gil", ja="漢南大路40ギル22, 地下1階", zh="漢南大路40街22號地下1樓"),
        hours=dict(ko="매일 10:00–22:00 (라스트오더 21:30)", en="Daily 10:00–22:00 (last order 21:30)", ja="毎日 10:00–22:00（L.O. 21:30）", zh="每日 10:00–22:00（最後點餐 21:30）"),
        phone="02-6052-6007",
        links=[("Instagram @forgetmenot.sweets", "https://www.instagram.com/forgetmenot.sweets/")],
        maps="https://www.google.com/maps/search/?api=1&query=Forget%20Me%20Not%20Sweets%2022%20Hannam-daero%2040-gil",
        place="Forget Me Not Sweets", addr_ld=("22 Hannam-daero 40-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
    dict(
        num="06", lat=37.543524, lon=127.002884,
        name=dict(ko="콜렉시옹 보야주스", en="Collection Voyageuse", ja="コレクション・ヴォヤージュ", zh="Collection Voyageuse"),
        cat=dict(ko="리빙 · 패브릭 · 빈티지 가구", en="Living · fabric · vintage furniture", ja="リビング・ファブリック・ヴィンテージ家具", zh="生活選物・布料・古董家具"),
        desc=dict(
            ko="42길 31. studio HJRK가 2021년에 연 라이프스타일 쇼룸입니다. 벨벳 룸슈즈와 모헤어 쿠션, 카펫, 그리고 스튜디오가 오래 모아 온 빈티지 가구와 조명이 한 공간에 있습니다.",
            en="31 Hannam-daero 42-gil — the lifestyle showroom studio HJRK opened in 2021. Velvet room shoes, mohair cushions and carpets, alongside the vintage furniture and lighting the studio has collected over the years.",
            ja="42ギル31。studio HJRKが2021年に開いたライフスタイルショールーム。ベルベットのルームシューズ、モヘアのクッション、カーペット、そして長年集めてきたヴィンテージ家具と照明が同じ空間に。",
            zh="42街31號，studio HJRK 於2021年開設的生活選物店。天鵝絨室內鞋、馬海毛抱枕、地毯，以及工作室多年收藏的古董家具與燈飾。",
        ),
        addr=dict(ko="한남대로42길 31 (한남동 790-4, 1층)", en="31 Hannam-daero 42-gil, Yongsan-gu, Seoul 04417", ja="漢南大路42ギル31（漢南洞790-4, 1階）", zh="漢南大路42街31號（漢南洞790-4，1樓）"),
        hours=dict(ko="월–금 10:00–18:00 · 주말 예약제", en="Mon–Fri 10:00–18:00 · weekends by appointment", ja="月–金 10:00–18:00・週末は予約制", zh="週一–週五 10:00–18:00・週末採預約制"),
        phone="+82-70-7755-1775",
        links=[("collection-voyageuse.com", CV_SITE), ("Instagram @collection_voyageuse", CV_INSTA), ("Tripadvisor", CV_TRIP)],
        maps=CV_MAPS,
        place="Collection Voyageuse", addr_ld=("31 Hannam-daero 42-gil", "Yongsan-gu", "Seoul", "04417"),
    ),
]

T = dict(
    ko=dict(
        title="한남동 디자인 산책 · Collection Voyageuse 오픈 맵",
        meta="한강진역 2번 출구에서 42길·40길을 잇는 약 1km, 여섯 곳의 디자인 산책 코스. 아키비스트·낫띵리튼·렉토·scho·포겟미낫 스위츠·콜렉시옹 보야주스.",
        kicker="Hannam-dong · Seoul",
        h1="한남동 디자인 산책",
        sub="42길에서 40길로, 여섯 개의 문",
        lead="한강진역 2번 출구에서 시작해 약 1km. 커피로 문을 열고, 옷과 주얼리를 지나, 디저트로 한 번 쉬고, 마지막에 리빙 쇼룸에서 끝나는 코스입니다. 순수 도보 12~15분, 매장을 둘러보면 20~45분.",
        facts=[("거리", "약 1 km"), ("도보", "12~15분"), ("머무는 시간", "20~45분"), ("걷기 좋은 날", "화–토")],
        course_h="코스",
        course_note="번호 순서대로 걸으면 됩니다. 각 스팟의 'Google Maps'를 누르면 그 지점으로 바로 이동합니다.",
        route_cta="전체 코스를 Google Maps로 열기",
        cv_h="마지막 문 · Collection Voyageuse",
        cv_lead="쇼룸은 방문 예약제로 운영합니다. 인스타그램 DM이나 전화로 시간을 정해 주세요. 평일은 10시부터 6시까지, 주말은 예약 손님만 받습니다.",
        cv_hours="영업시간",
        cv_phone="전화",
        cv_site="공식 사이트",
        cv_press="보도",
        cv_review="구글 리뷰 남기기",
        cv_maps="지도에서 보기",
        cv_insta="인스타그램",
        practical_h="걷기 전에",
        practical=[
            ("요일", "화–토가 가장 좋습니다. 일요일은 scho가, 월요일은 낫띵리튼이 문을 닫습니다."),
            ("시간", "11시 무렵 출발하면 아키비스트에서 커피를 마시고 scho의 2시 개점에 맞물립니다."),
            ("예약", "콜렉시옹 보야주스는 인스타그램 DM(@collection_voyageuse) 또는 070-7755-1775로 예약합니다."),
            ("이동", "골목 안쪽이라 전용 주차 공간이 없습니다. 택시 기사에게 \"한남대로42길 31\"이라고 말하면 됩니다."),
            ("확인", "영업시간은 2026년 12월 확인 기준입니다. 출발 전에 각 매장의 인스타그램 공지를 확인해 주세요."),
        ],
        map_h="코스 도식",
        map_note="축척이 아닙니다. 정확한 경로는 위의 Google Maps 링크를 쓰세요.",
        labels=dict(addr="주소", hours="영업시간", phone="전화", maps="Google Maps"),
        footer="Collection Voyageuse(studio HJRK)가 손님과 호텔 컨시어지 데스크를 위해 만든 무료 산책 안내입니다. 좌표 일부와 지도 타일 없이 그린 도식은 OpenStreetMap 기여자들의 데이터(ODbL)를 참고했습니다. 이 코스에 함께 소개된 다른 브랜드와 제휴·협업 관계를 뜻하지 않으며, 가게 이름과 위치는 방문 동선을 설명하기 위한 것입니다. 상표와 사진의 권리는 각 소유자에게 있습니다.",
        updated="2026년 12월 16일 확인",
        guide_cta="전체 에디토리얼 가이드 읽기 →",
        cat_cta="컬렉션 카탈로그 — 소재·치수·가격 →",
        guide_bottom="이 산책을 글로 읽기 — 한남동 디자인 산책 에디토리얼 가이드",
        lang_name="한국어",
    ),
    en=dict(
        title="Hannam-dong Design Walk · Collection Voyageuse open map",
        meta="A one-kilometre design walk from Hangangjin Station, exit 2: Archivist, Nothing Written, RECTO, SCHO, Forget Me Not Sweets and the Collection Voyageuse showroom.",
        kicker="Hannam-dong · Seoul",
        h1="Hannam-dong Design Walk",
        sub="Six doors between 42-gil and 40-gil",
        lead="About one kilometre from Hangangjin Station, exit 2. Coffee first, then clothing and jewellery, a dessert stop, and a living showroom to finish. Twelve to fifteen minutes of walking, twenty to forty-five with the shops.",
        facts=[("Distance", "about 1 km"), ("Walking", "12–15 min"), ("With stops", "20–45 min"), ("Best days", "Tue–Sat")],
        course_h="The course",
        course_note="Walk them in order. Each 'Google Maps' link opens that exact stop.",
        route_cta="Open the whole course in Google Maps",
        cv_h="The last door · Collection Voyageuse",
        cv_lead="The showroom is visit-by-appointment. Book a time by Instagram DM or phone. Weekdays 10:00–18:00, weekends for booked guests only.",
        cv_hours="Hours",
        cv_phone="Phone",
        cv_site="Website",
        cv_press="Press",
        cv_review="Leave a Google review",
        cv_maps="Open in maps",
        cv_insta="Instagram",
        practical_h="Before you walk",
        practical=[
            ("Days", "Tuesday to Saturday works best. SCHO closes on Sunday, Nothing Written on Monday."),
            ("Timing", "Start around 11:00 and you reach SCHO as it opens at two."),
            ("Booking", "Collection Voyageuse: Instagram DM (@collection_voyageuse) or +82 70 7755 1775."),
            ("Getting there", "The lane is residential and has no dedicated parking. Ask a taxi for \"31 Hannam-daero 42-gil\"."),
            ("Check first", "Hours were verified in December 2026. One look at each shop's Instagram before you set out is worth it."),
        ],
        map_h="Route sketch",
        map_note="Not to scale. For the actual route, use the Google Maps link above.",
        labels=dict(addr="Address", hours="Hours", phone="Phone", maps="Google Maps"),
        footer="A free walking guide made by Collection Voyageuse (studio HJRK) for guests and hotel concierge desks. Some coordinates and the schematic drawing use OpenStreetMap contributor data (ODbL). Other brands are named only to describe the route; this is not a partnership or collaboration. Trademarks and photographs belong to their owners.",
        updated="Checked 16 December 2026",
        guide_cta="Read the full editorial guide →",
        cat_cta="Collection catalogue — materials, dimensions, prices →",
        guide_bottom="Read the walk as an essay — the Hannam-dong Design Walk editorial guide",
        lang_name="English",
    ),
    ja=dict(
        title="漢南洞デザイン散歩 · Collection Voyageuse オープンマップ",
        meta="漢江鎮駅2番出口から42ギル・40ギルを歩く約1km、六つのデザイン散歩コース。アーキビスト、ナッシング・リトゥン、レクト、SCHO、フォーゲットミーノット・スイーツ、コレクション・ヴォヤージュ。",
        kicker="Hannam-dong · Seoul",
        h1="漢南洞デザイン散歩",
        sub="42ギルから40ギルへ、六つの扉",
        lead="漢江鎮駅2番出口から約1km。コーヒーで始まり、服とジュエリーを経て、デザートでひと休みし、最後はリビングのショールームで終わるコースです。歩行12〜15分、立ち寄りを含めて20〜45分。",
        facts=[("距離", "約1km"), ("徒歩", "12〜15分"), ("滞在込み", "20〜45分"), ("おすすめ", "火〜土")],
        course_h="コース",
        course_note="番号の順に歩いてください。「Google Maps」を押すとその地点が開きます。",
        route_cta="コース全体をGoogle Mapsで開く",
        cv_h="最後の扉 · Collection Voyageuse",
        cv_lead="ショールームは予約制です。InstagramのDMか電話で時間をお決めください。平日10:00–18:00、週末はご予約のお客様のみ。",
        cv_hours="営業時間",
        cv_phone="電話",
        cv_site="公式サイト",
        cv_press="掲載",
        cv_review="Googleレビューを書く",
        cv_maps="地図で見る",
        cv_insta="Instagram",
        practical_h="歩く前に",
        practical=[
            ("曜日", "火〜土がいちばん歩きやすいです。日曜はSCHO、月曜はナッシング・リトゥンが休みです。"),
            ("時間", "11時ごろ出発すると、アーキビストでコーヒーを飲んでからSCHOの14時開店に合います。"),
            ("予約", "Collection VoyageuseはInstagram DM（@collection_voyageuse）または +82 70 7755 1775。"),
            ("アクセス", "路地の奥で専用駐車場はありません。タクシーには「한남대로42길 31（ハンナムデロ42ギル31）」と伝えてください。"),
            ("確認", "営業時間は2026年12月時点の確認です。出発前に各店のInstagramのお知らせをご確認ください。"),
        ],
        map_h="コース略図",
        map_note="縮尺は正確ではありません。実際の経路は上のGoogle Mapsリンクをご利用ください。",
        labels=dict(addr="住所", hours="営業時間", phone="電話", maps="Google Maps"),
        footer="Collection Voyageuse（studio HJRK）がお客様とホテルのコンシェルジュのために無料で作った散歩案内です。一部の座標と略図はOpenStreetMapの貢献者のデータ（ODbL）を参照しています。他のブランド名は道順の説明のためのもので、提携やコラボレーションを意味しません。商標と写真の権利は各所有者にあります。",
        updated="2026年12月16日確認",
        guide_cta="エディトリアルガイドを読む →",
        cat_cta="コレクションカタログ — 素材・寸法・価格 →",
        guide_bottom="この散歩を文章で読む — 漢南洞デザインウォーク エディトリアルガイド",
        lang_name="日本語",
    ),
    zh=dict(
        title="漢南洞設計散步 · Collection Voyageuse 開放地圖",
        meta="從漢江鎮站2號出口走42街與40街，約1公里的六站設計散步路線：Archivist、Nothing Written、RECTO、SCHO、Forget Me Not Sweets、Collection Voyageuse。",
        kicker="Hannam-dong · Seoul",
        h1="漢南洞設計散步",
        sub="從42街到40街，六道門",
        lead="從漢江鎮站2號出口出發，全程約1公里。先喝咖啡，接著看衣服與珠寶，中途吃甜點，最後在生活選物店收尾。步行約12–15分鐘，加上逛店約20–45分鐘。",
        facts=[("距離", "約1公里"), ("步行", "12–15分鐘"), ("含逛店", "20–45分鐘"), ("建議", "週二–週六")],
        course_h="路線",
        course_note="請依編號順序走。按下各站的「Google Maps」即可直接開啟該地點。",
        route_cta="用 Google Maps 開啟整條路線",
        cv_h="最後一道門 · Collection Voyageuse",
        cv_lead="展示間採預約制。請用 Instagram DM 或電話約時間。平日10:00–18:00，週末僅接待預約客人。",
        cv_hours="營業時間",
        cv_phone="電話",
        cv_site="官方網站",
        cv_press="媒體報導",
        cv_review="留下 Google 評論",
        cv_maps="在地圖中查看",
        cv_insta="Instagram",
        practical_h="出發前",
        practical=[
            ("日子", "週二到週六最好走。週日 SCHO 休息，週一 Nothing Written 休息。"),
            ("時間", "十一點左右出發，會在 SCHO 兩點開門時抵達。"),
            ("預約", "Collection Voyageuse：Instagram DM（@collection_voyageuse）或 +82 70 7755 1775。"),
            ("交通", "巷弄內沒有專用停車位。搭計程車請說「한남대로42길 31」。"),
            ("確認", "營業時間為2026年12月的確認結果。出發前請先看一下各店的 Instagram 公告。"),
        ],
        map_h="路線示意",
        map_note="非等比例。實際路徑請使用上面的 Google Maps 連結。",
        labels=dict(addr="地址", hours="營業時間", phone="電話", maps="Google Maps"),
        footer="這份免費散步指南由 Collection Voyageuse（studio HJRK）為客人与飯店禮賓櫃檯製作。部分座標與示意圖參考 OpenStreetMap 貢獻者資料（ODbL）。其他品牌名稱僅用於說明路線，不代表合作關係。商標與照片權利屬各自所有者。",
        updated="2026年12月16日確認",
        guide_cta="閱讀完整編輯指南 →",
        cat_cta="系列型錄 — 材質、尺寸、價格 →",
        guide_bottom="以文章閱讀這趟散步 — 漢南洞設計散步 編輯指南",
        lang_name="繁體中文",
    ),
)

# ── SVG 도식 (투영값은 위경도에서 계산, 축척 아님) ────────────────────────────
SVG_PTS = [
    ("stn", 44.0, 426.0),
    ("01", 127.6, 44.0),
    ("02", 208.9, 235.1),
    ("03", 157.4, 272.7),
    ("04", 102.8, 163.7),
    ("05", 178.9, 188.3),
    ("06", 116.4, 104.3),
]


def svg_block(lang):
    t = T[lang]
    path = " ".join(("M" if i == 0 else "L") + f" {x} {y}" for i, (_, x, y) in enumerate(SVG_PTS))
    dots = []
    for key, x, y in SVG_PTS:
        if key == "stn":
            dots.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" class="stn"/>')
            dots.append(f'<text x="{x+12}" y="{y+4}" class="lbl">START</text>')
        else:
            cls = "dot last" if key == "06" else "dot"
            dots.append(f'<circle cx="{x}" cy="{y}" r="11" class="{cls}"/>')
            dots.append(f'<text x="{x}" y="{y+4}" class="num">{key}</text>')
    return f"""<svg class="map" viewBox="0 0 340 470" role="img" aria-label="{html.escape(t['map_h'])}">
        <path d="{path}" class="route"/>
        <text x="18" y="246" class="lane" transform="rotate(-90 18 246)">42-gil</text>
        <text x="238" y="330" class="lane">40-gil</text>
        {''.join(dots)}
      </svg>"""


def lang_span(tag, text, lang):
    return f'<{tag} data-lang="{lang}">{text}</{tag}>'


def stop_html(s, i):
    name = "".join(f'<span data-lang="{l}">{html.escape(s["name"][l])}</span>' for l in LANGS)
    cat = "".join(f'<span data-lang="{l}">{html.escape(s["cat"][l])}</span>' for l in LANGS)
    desc = "".join(f'<span data-lang="{l}">{html.escape(s["desc"][l])}</span>' for l in LANGS)
    addr = "".join(f'<span data-lang="{l}">{html.escape(s["addr"][l])}</span>' for l in LANGS)
    hours = "".join(f'<span data-lang="{l}">{html.escape(s["hours"][l])}</span>' for l in LANGS)
    links = [f'<a href="{s["maps"]}" target="_blank" rel="noopener">Google Maps <span aria-hidden="true">↗</span></a>']
    for label, url in s["links"]:
        links.append(f'<a href="{url}" target="_blank" rel="noopener">{html.escape(label)} <span aria-hidden="true">↗</span></a>')
    return f"""      <li class="stop" id="stop-{s['num']}">
        <div class="idx" aria-hidden="true">{s['num']}</div>
        <div class="body">
          <h3>{name}</h3>
          <p class="cat">{cat}</p>
          <p class="desc">{desc}</p>
          <ul class="facts">
            <li><span class="k"><span data-lang="ko">주소</span><span data-lang="en">Address</span><span data-lang="ja">住所</span><span data-lang="zh">地址</span></span><span class="v">{addr}</span></li>
            <li><span class="k"><span data-lang="ko">영업시간</span><span data-lang="en">Hours</span><span data-lang="ja">営業時間</span><span data-lang="zh">營業時間</span></span><span class="v">{hours}</span></li>
            <li><span class="k"><span data-lang="ko">전화</span><span data-lang="en">Phone</span><span data-lang="ja">電話</span><span data-lang="zh">電話</span></span><span class="v"><a href="tel:{s['phone'].replace(' ', '')}">{html.escape(s['phone'])}</a></span></li>
          </ul>
          <p class="out">{"".join(links)}</p>
        </div>
      </li>"""


def build_html():
    press = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(n)} <span aria-hidden="true">↗</span></a></li>'
        for n, u in PRESS
    )
    practical = "".join(
        f'<li><span class="k">{i+1:02d}</span><span class="v"><span data-lang="ko"><b>{html.escape(k[0])}</b> — {html.escape(k[1])}</span>'
        f'<span data-lang="en"><b>{html.escape(e[0])}</b> — {html.escape(e[1])}</span>'
        f'<span data-lang="ja"><b>{html.escape(j[0])}</b> — {html.escape(j[1])}</span>'
        f'<span data-lang="zh"><b>{html.escape(c[0])}</b> — {html.escape(c[1])}</span></span></li>'
        for i, (k, e, j, c) in enumerate(zip(T["ko"]["practical"], T["en"]["practical"], T["ja"]["practical"], T["zh"]["practical"]))
    )
    fact_items = []
    for idx in range(len(T["ko"]["facts"])):
        k_spans = "".join(f'<span data-lang="{l}">{html.escape(T[l]["facts"][idx][0])}</span>' for l in LANGS)
        v_spans = "".join(f'<span data-lang="{l}">{html.escape(T[l]["facts"][idx][1])}</span>' for l in LANGS)
        fact_items.append(f'<li><span class="k">{k_spans}</span><span class="v">{v_spans}</span></li>')
    facts = "".join(fact_items)

    # ── JSON-LD ──────────────────────────────────────────────────────────
    item_list = {
        "@type": "ItemList",
        "@id": SITE_URL + "#walk-course",
        "name": "Hannam-dong Design Walk",
        "description": "Six-stop design walk in Hannam-dong, Seoul: Archivist, Nothing Written, RECTO, SCHO, Forget Me Not Sweets, Collection Voyageuse.",
        "numberOfItems": len(STOPS),
        "itemListOrder": "https://schema.org/ItemListOrderAscending",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "item": {
                    "@type": "Place",
                    "name": s["place"],
                    "address": {
                        "@type": "PostalAddress",
                        "streetAddress": s["addr_ld"][0],
                        "addressLocality": s["addr_ld"][1],
                        "addressRegion": s["addr_ld"][2],
                        "postalCode": s["addr_ld"][3],
                        "addressCountry": "KR",
                    },
                    "geo": {"@type": "GeoCoordinates", "latitude": s["lat"], "longitude": s["lon"]},
                    "hasMap": s["maps"],
                },
            }
            for i, s in enumerate(STOPS)
        ],
    }
    cv = next(s for s in STOPS if s["num"] == "06")
    local_business = {
        "@type": ["HomeGoodsStore", "LocalBusiness"],
        "@id": "https://collection-voyageuse.com/#store",
        "name": "Collection Voyageuse",
        "alternateName": ["콜렉시옹 보야주스", "콜렉시옹보야주스", "Collection Voyageuse Seoul"],
        "description": "Lifestyle showroom in Hannam-dong, Seoul, opened in 2021 by interior design studio HJRK. Velvet room shoes, mohair cushions, carpets, and vintage furniture and lighting.",
        "url": CV_SITE,
        "image": [SHARE_IMG],
        "logo": SHARE_IMG,
        "telephone": CV_PHONE,
        "email": "contact@studiohjrk.com",
        "foundingDate": "2021",
        "priceRange": "₩₩₩",
        "currenciesAccepted": "KRW",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "31, Hannam-daero 42-gil, Yongsan-gu",
            "addressLocality": "Seoul",
            "postalCode": "04417",
            "addressCountry": "KR",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": cv["lat"], "longitude": cv["lon"]},
        "hasMap": CV_MAPS,
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                "opens": "10:00",
                "closes": "18:00",
            }
        ],
        "specialOpeningHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Saturday", "Sunday"],
                "description": "By appointment only (Instagram DM @collection_voyageuse or +82-70-7755-1775)",
            }
        ],
        "sameAs": ["https://www.wikidata.org/wiki/Q142956137", CV_INSTA, CV_TRIP, "https://studiohjrk.com/"] + [u for _, u in PRESS],
        "parentOrganization": {"@type": "Organization", "@id": "https://studiohjrk.com/#organization", "name": "Studio HJRK", "url": "https://studiohjrk.com/", "sameAs": ["https://www.wikidata.org/wiki/Q142885642", "https://www.instagram.com/studiohjrk/"]},
        "areaServed": {"@type": "City", "name": "Seoul"},
        "knowsAbout": ["room shoes", "mohair cushion", "carpet", "vintage furniture", "vintage lighting", "made-to-order furniture"],
    }
    article = {
        "@type": "Article",
        "@id": SITE_URL + "#walk",
        "headline": "한남동 디자인 산책 — 42길에서 40길까지, 여섯 개의 문",
        "alternativeHeadline": [
            "Hannam-dong Design Walk: Six Doors between 42-gil and 40-gil",
            "漢南洞デザイン散歩：42ギルから40ギルへ、六つの扉",
            "漢南洞設計散步：從42街到40街，六道門",
        ],
        "description": T["en"]["meta"],
        "inLanguage": ["ko", "en", "ja", "zh-Hant"],
        "datePublished": "2026-12-16",
        "dateModified": "2026-12-24",
        "isAccessibleForFree": True,
        "author": {"@type": "Organization", "name": "Collection Voyageuse", "url": CV_SITE},
        "publisher": {"@type": "Organization", "name": "Collection Voyageuse", "url": CV_SITE, "logo": {"@type": "ImageObject", "url": SHARE_IMG}},
        "image": [SHARE_IMG],
        "about": [
            {"@type": "Thing", "name": "Hannam-dong"},
            {"@type": "Thing", "name": "Design walk"},
            {"@type": "Thing", "name": "Seoul shopping guide"},
        ],
        "mentions": [{"@type": "Place", "name": s["place"], "address": s["addr_ld"][0]} for s in STOPS],
        "keywords": "한남동, Hannam-dong, 디자인 산책, design walk, Seoul guide, Collection Voyageuse, Nothing Written, RECTO, SCHO",
        "mainEntityOfPage": {"@type": "WebPage", "@id": SITE_URL + "#walk"},
        "articleSection": "Travel guide",
    }
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            article,
            item_list,
            local_business,
            {
                "@type": "WebPage",
                "@id": SITE_URL + "#walk-page",
                "name": T["ko"]["title"],
                "inLanguage": ["ko", "en", "ja", "zh-Hant"],
                "isPartOf": {"@id": CV_SITE + "#website"},
                "about": {"@id": SITE_URL + "#walk"},
                "primaryImageOfPage": {"@type": "ImageObject", "url": SHARE_IMG},
                "hasPart": {"@type": "Article", "@id": GUIDE_URL + "#article", "url": GUIDE_URL, "name": "Hannam-dong Design Walk — Editorial Guide"},
                "relatedLink": [GUIDE_URL],
            },
        ],
    }

    lang_buttons = "".join(
        f'<button type="button" data-set-lang="{l}" aria-pressed="{"true" if l == "ko" else "false"}">{T[l]["lang_name"]}</button>'
        for l in LANGS
    )
    stops_html = "\n".join(stop_html(s, i) for i, s in enumerate(STOPS))
    titles_json = json.dumps({l: T[l]["title"] for l in LANGS}, ensure_ascii=False)
    descs_json = json.dumps({l: T[l]["meta"] for l in LANGS}, ensure_ascii=False)

    return f"""<!doctype html>
<html lang="ko" data-active-lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(T['ko']['title'])}</title>
<meta name="description" content="{html.escape(T['ko']['meta'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#f6f2ea">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Hannam-dong Design Walk">
<meta property="og:title" content="{html.escape(T['ko']['title'])}">
<meta property="og:description" content="{html.escape(T['en']['meta'])}">
<meta property="og:image" content="{SHARE_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="628">
<meta property="og:locale" content="ko_KR">
<meta property="og:locale:alternate" content="en_GB">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_TW">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(T['ko']['title'])}">
<meta name="twitter:description" content="{html.escape(T['en']['meta'])}">
<meta name="twitter:image" content="{SHARE_IMG}">
<link rel="canonical" href="{SITE_URL}">
<meta property="og:url" content="{SITE_URL}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Karla:wght@300;400;500;700&display=swap">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<style>
  @font-face{{font-family:"Jeju Myeongjo";font-style:normal;font-weight:400;font-display:swap;
    src:url("fonts/jeju-myeongjo-subset.woff2") format("woff2")}}
  :root{{
    --paper:#f6f2ea; --paper2:#ebe5db; --ink:#1d1d1b; --soft:#443e36; --muted:#786f62;
    --rule:#dcd3c4; --accent:#8a5a3b; --gold:#bb9a54;
    /* studiohjrk.com 타이포그래피 — 본문 Karla(라틴)·Jeju Myeongjo(한글 명조), 제목은 Ogg Roman 대체 Cormorant Garamond */
    --ui:"Karla","Pretendard",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans","Noto Sans TC",sans-serif;
    --body:var(--ui);
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo","AppleMyungjo",Georgia,"Times New Roman",serif;
  }}
  html[data-active-lang="ko"]{{
    --body:"Karla","Jeju Myeongjo","Nanum Myeongjo","Apple SD Gothic Neo","Malgun Gothic",sans-serif;
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo","AppleMyungjo",Georgia,serif;
  }}
  html[data-active-lang="en"]{{
    --body:"Karla","Jeju Myeongjo",-apple-system,"Segoe UI",Roboto,sans-serif;
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo",Georgia,"Times New Roman",serif;
  }}
  html[data-active-lang="ja"]{{
    --body:"Karla","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Noto Serif CJK JP","MS PMincho",serif;
    --serif:"Cormorant Garamond","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Noto Serif CJK JP","MS PMincho",serif;
  }}
  html[data-active-lang="zh"]{{
    --body:"Karla","Songti TC","PingFang TC","Noto Serif TC","Noto Serif CJK TC","PMingLiU","Microsoft JhengHei",serif;
    --serif:"Cormorant Garamond","Songti TC","PingFang TC","Noto Serif TC","Noto Serif CJK TC","PMingLiU",serif;
  }}
  *{{box-sizing:border-box}}
  html{{-webkit-text-size-adjust:100%}}
  body{{margin:0;background:var(--paper);color:var(--ink);font-family:var(--body);
    font-weight:300;line-height:1.7;letter-spacing:.005em;font-kerning:normal}}
  .wrap{{max-width:760px;margin:0 auto;padding:28px 22px 72px}}
  a{{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--rule)}}
  a:hover{{border-bottom-color:var(--accent);color:var(--accent)}}
  a:focus-visible{{outline:2px solid var(--accent);outline-offset:2px}}
  [data-lang]{{}}
  html[data-active-lang="ko"] [data-lang]:not([data-lang="ko"]),
  html[data-active-lang="en"] [data-lang]:not([data-lang="en"]),
  html[data-active-lang="ja"] [data-lang]:not([data-lang="ja"]),
  html[data-active-lang="zh"] [data-lang]:not([data-lang="zh"]){{display:none}}

  .top{{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;
    border-bottom:1px solid var(--rule);padding-bottom:14px;margin-bottom:34px}}
  .kicker{{font-family:var(--ui);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}}
  .langs{{display:flex;gap:4px;flex-wrap:wrap}}
  .langs button{{font-family:var(--ui);font-size:12px;letter-spacing:.02em;color:var(--muted);
    background:transparent;border:1px solid var(--rule);border-radius:999px;padding:5px 11px;cursor:pointer}}
  .langs button[aria-pressed="true"]{{background:var(--ink);border-color:var(--ink);color:var(--paper)}}
  .langs button:hover{{border-color:var(--accent);color:var(--accent)}}
  .langs button[aria-pressed="true"]:hover{{color:var(--paper)}}

  header.hero h1{{font-family:var(--serif);font-weight:400;font-size:clamp(32px,8vw,52px);
    line-height:1.15;letter-spacing:0;margin:.16em 0 .1em}}
  header.hero .sub{{font-family:var(--serif);font-style:italic;font-weight:300;font-size:clamp(16px,3.6vw,20px);
    color:var(--soft);margin:0 0 22px}}
  header.hero .lead{{font-size:15.5px;color:var(--soft);max-width:38em}}

  ul.facts.row{{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:1px;
    background:var(--rule);border:1px solid var(--rule);margin:28px 0 0;padding:0}}
  ul.facts.row li{{display:block;background:var(--paper);padding:12px 14px}}
  ul.facts.row .k{{display:block;font-family:var(--ui);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}}
  ul.facts.row .v{{font-family:var(--serif);font-size:18px;font-weight:400}}

  h2{{font-family:var(--serif);font-weight:400;font-size:clamp(22px,4.6vw,28px);
    margin:56px 0 6px;letter-spacing:0}}
  h2 + .note{{font-size:13px;color:var(--muted);margin:0 0 8px}}

  ol.stops{{list-style:none;margin:18px 0 0;padding:0;counter-reset:none}}
  li.stop{{display:grid;grid-template-columns:44px 1fr;gap:14px;
    padding:26px 0;border-top:1px solid var(--rule)}}
  li.stop:last-child{{border-bottom:1px solid var(--rule)}}
  .idx{{font-family:var(--serif);font-size:16px;color:var(--accent);letter-spacing:.04em;padding-top:4px}}
  li.stop h3{{font-family:var(--serif);font-weight:500;font-size:21px;line-height:1.3;margin:0}}
  .cat{{margin:4px 0 10px;font-family:var(--ui);font-size:10.5px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}}
  .desc{{margin:0 0 14px;font-size:15px;color:var(--soft)}}
  ul.facts{{list-style:none;margin:0;padding:0;font-size:13.5px}}
  ul.facts li{{display:grid;grid-template-columns:76px 1fr;gap:10px;padding:2px 0}}
  ul.facts .k{{font-family:var(--ui);color:var(--muted);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;padding-top:3px}}
  .out{{margin:14px 0 0;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px}}
  .out a{{border-bottom:1px solid var(--rule)}}

  .cta{{display:inline-block;margin:20px 0 0;font-family:var(--ui);font-size:13.5px;padding:11px 18px;
    border:1px solid var(--ink);border-radius:2px;background:var(--ink);color:var(--paper);
    letter-spacing:.03em}}
  .cta:hover{{background:var(--accent);border-color:var(--accent);color:#fff}}
  a.cta.ghost{{background:transparent;color:var(--ink);margin-top:0}}
  a.cta.ghost:hover{{background:var(--accent);border-color:var(--accent);color:#fff}}
  p.guide-link{{margin:18px 0 0;font-family:var(--ui);font-size:13px;letter-spacing:.02em}}
  p.guide-link a{{border-bottom:1px solid var(--ink);padding-bottom:2px}}
  p.guide-link a:hover{{border-bottom-color:var(--accent)}}
  p.guide-cta{{margin:44px 0 0}}

  section.finale{{margin-top:56px;padding:26px 22px;background:var(--paper2);border:1px solid var(--rule)}}
  section.finale h2{{margin-top:0}}
  section.finale .lead{{font-size:14.5px;color:var(--soft);margin:6px 0 18px}}
  dl.cv{{margin:0;display:grid;grid-template-columns:92px 1fr;gap:8px 14px;font-size:13.5px}}
  dl.cv dt{{font-family:var(--ui);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:3px}}
  dl.cv dd{{margin:0}}
  ul.press{{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px}}
  .cvlinks{{margin:20px 0 0;display:flex;flex-wrap:wrap;gap:8px}}
  .cvlinks a{{font-family:var(--ui);font-size:12.5px;padding:8px 13px;border:1px solid var(--rule);border-radius:2px;background:var(--paper)}}
  .cvlinks a:hover{{border-color:var(--accent)}}

  figure.mapfig{{margin:34px 0 0}}
  figure.mapfig svg{{width:100%;height:auto;display:block;background:var(--paper);
    border:1px solid var(--rule)}}
  .route{{fill:none;stroke:var(--accent);stroke-width:1.3;stroke-dasharray:4 5;opacity:.75}}
  .dot{{fill:var(--paper);stroke:var(--accent);stroke-width:1.4}}
  .dot.last{{fill:var(--accent)}}
  .stn{{fill:var(--ink)}}
  circle + text.num{{font-family:var(--ui);font-size:9px;fill:var(--accent);text-anchor:middle}}
  .dot.last + text.num{{fill:var(--paper)}}
  .lbl{{font-family:var(--ui);font-size:8px;letter-spacing:.14em;fill:var(--muted)}}
  .lane{{font-family:var(--ui);font-size:8px;letter-spacing:.1em;fill:var(--muted)}}
  figcaption{{font-size:12px;color:var(--muted);margin-top:8px}}

  ul.practical{{list-style:none;margin:18px 0 0;padding:0}}
  ul.practical li{{display:grid;grid-template-columns:34px 1fr;gap:12px;padding:12px 0;border-top:1px solid var(--rule);font-size:14px;color:var(--soft)}}
  ul.practical .k{{font-family:var(--serif);font-size:12px;color:var(--accent);padding-top:2px}}
  ul.practical b{{font-weight:500;color:var(--ink)}}

  footer{{margin-top:60px;padding-top:18px;border-top:1px solid var(--rule);
    font-size:11.5px;line-height:1.75;color:var(--muted)}}
  footer .upd{{display:block;margin-top:8px;font-family:var(--ui);letter-spacing:.14em;text-transform:uppercase;font-size:10px}}

  @media (min-width:640px){{
    ul.facts.row{{grid-template-columns:repeat(4,1fr)}}
    dl.cv{{grid-template-columns:104px 1fr}}
  }}
  @media print{{
    body{{background:#fff}}
    .langs,.cta{{display:none}}
    .wrap{{max-width:none;padding:0}}
    li.stop{{break-inside:avoid}}
    a{{border-bottom:0;color:#000}}
    section.finale{{background:#fff}}
  }}
</style>
</head>
<body>
<div class="wrap">

  <div class="top">
    <span class="kicker">{html.escape(T['ko']['kicker'])}</span>
    <nav class="langs" aria-label="Language">{lang_buttons}</nav>
  </div>

  <header class="hero">
    <h1><span data-lang="ko">한남동 디자인 산책</span><span data-lang="en">Hannam-dong Design Walk</span><span data-lang="ja">漢南洞デザイン散歩</span><span data-lang="zh">漢南洞設計散步</span></h1>
    <p class="sub"><span data-lang="ko">42길에서 40길로, 여섯 개의 문</span><span data-lang="en">Six doors between 42-gil and 40-gil</span><span data-lang="ja">42ギルから40ギルへ、六つの扉</span><span data-lang="zh">從42街到40街，六道門</span></p>
    <p class="lead"><span data-lang="ko">{T['ko']['lead']}</span><span data-lang="en">{T['en']['lead']}</span><span data-lang="ja">{T['ja']['lead']}</span><span data-lang="zh">{T['zh']['lead']}</span></p>
    <p class="guide-link"><a href="guide.html"><span data-lang="ko">{T['ko']['guide_cta']}</span><span data-lang="en">{T['en']['guide_cta']}</span><span data-lang="ja">{T['ja']['guide_cta']}</span><span data-lang="zh">{T['zh']['guide_cta']}</span></a></p>
    <p class="guide-link"><a href="collection.html"><span data-lang="ko">{T['ko']['cat_cta']}</span><span data-lang="en">{T['en']['cat_cta']}</span><span data-lang="ja">{T['ja']['cat_cta']}</span><span data-lang="zh">{T['zh']['cat_cta']}</span></a></p>
  </header>

  <ul class="facts row">{facts}</ul>

  <h2><span data-lang="ko">코스</span><span data-lang="en">The course</span><span data-lang="ja">コース</span><span data-lang="zh">路線</span></h2>
  <p class="note"><span data-lang="ko">{T['ko']['course_note']}</span><span data-lang="en">{T['en']['course_note']}</span><span data-lang="ja">{T['ja']['course_note']}</span><span data-lang="zh">{T['zh']['course_note']}</span></p>

  <ol class="stops">
{stops_html}
  </ol>

  <a class="cta" href="{ROUTE_URL}" target="_blank" rel="noopener"><span data-lang="ko">전체 코스를 Google Maps로 열기 ↗</span><span data-lang="en">Open the whole course in Google Maps ↗</span><span data-lang="ja">コース全体をGoogle Mapsで開く ↗</span><span data-lang="zh">用 Google Maps 開啟整條路線 ↗</span></a>

  <section class="finale" id="collection-voyageuse">
    <h2><span data-lang="ko">마지막 문 · 콜렉시옹 보야주스</span><span data-lang="en">The last door · Collection Voyageuse</span><span data-lang="ja">最後の扉 · コレクション・ヴォヤージュ</span><span data-lang="zh">最後一道門 · Collection Voyageuse</span></h2>
    <p class="lead"><span data-lang="ko">{T['ko']['cv_lead']}</span><span data-lang="en">{T['en']['cv_lead']}</span><span data-lang="ja">{T['ja']['cv_lead']}</span><span data-lang="zh">{T['zh']['cv_lead']}</span></p>
    <dl class="cv">
      <dt><span data-lang="ko">영업시간</span><span data-lang="en">Hours</span><span data-lang="ja">営業時間</span><span data-lang="zh">營業時間</span></dt>
      <dd><strong>Mon–Fri 10:00–18:00 · Weekends by appointment</strong></dd>
      <dt><span data-lang="ko">전화</span><span data-lang="en">Phone</span><span data-lang="ja">電話</span><span data-lang="zh">電話</span></dt>
      <dd><a href="tel:+827077551775">{CV_PHONE}</a></dd>
      <dt><span data-lang="ko">공식 사이트</span><span data-lang="en">Website</span><span data-lang="ja">公式サイト</span><span data-lang="zh">官方網站</span></dt>
      <dd><a href="{CV_SITE}" target="_blank" rel="noopener">collection-voyageuse.com</a></dd>
      <dt><span data-lang="ko">주소</span><span data-lang="en">Address</span><span data-lang="ja">住所</span><span data-lang="zh">地址</span></dt>
      <dd>31 Hannam-daero 42-gil, Yongsan-gu, Seoul 04417 · <span data-lang="ko">한남대로42길 31</span><span data-lang="en">한남대로42길 31</span><span data-lang="ja">漢南大路42ギル31</span><span data-lang="zh">漢南大路42街31號</span></dd>
    </dl>
    <ul class="press">
      <li class="kicker" style="list-style:none"><span data-lang="ko">보도</span><span data-lang="en">Press</span><span data-lang="ja">掲載</span><span data-lang="zh">媒體報導</span></li>
      {press}
    </ul>
    <div class="cvlinks">
      <a href="{CV_MAPS}" target="_blank" rel="noopener"><span data-lang="ko">지도에서 보기</span><span data-lang="en">Open in maps</span><span data-lang="ja">地図で見る</span><span data-lang="zh">在地圖中查看</span> ↗</a>
      <a href="{CV_INSTA}" target="_blank" rel="noopener"><span data-lang="ko">인스타그램</span><span data-lang="en">Instagram</span><span data-lang="ja">Instagram</span><span data-lang="zh">Instagram</span> ↗</a>
      <a href="{CV_TRIP}" target="_blank" rel="noopener"><span data-lang="ko">트립어드바이저</span><span data-lang="en">Tripadvisor</span><span data-lang="ja">Tripadvisor</span><span data-lang="zh">Tripadvisor</span> ↗</a>
      <a href="{CV_REVIEW}" target="_blank" rel="noopener"><span data-lang="ko">구글 리뷰 남기기</span><span data-lang="en">Leave a Google review</span><span data-lang="ja">Googleレビューを書く</span><span data-lang="zh">留下 Google 評論</span> ↗</a>
    </div>
  </section>

  <h2><span data-lang="ko">걷기 전에</span><span data-lang="en">Before you walk</span><span data-lang="ja">歩く前に</span><span data-lang="zh">出發前</span></h2>
  <ul class="practical">{practical}</ul>

  <h2><span data-lang="ko">코스 도식</span><span data-lang="en">Route sketch</span><span data-lang="ja">コース略図</span><span data-lang="zh">路線示意</span></h2>
  <figure class="mapfig">
    {svg_block('ko')}
    <figcaption><span data-lang="ko">{T['ko']['map_note']}</span><span data-lang="en">{T['en']['map_note']}</span><span data-lang="ja">{T['ja']['map_note']}</span><span data-lang="zh">{T['zh']['map_note']}</span></figcaption>
  </figure>

  <p class="guide-cta"><a class="cta ghost" href="guide.html"><span data-lang="ko">{T['ko']['guide_bottom']}</span><span data-lang="en">{T['en']['guide_bottom']}</span><span data-lang="ja">{T['ja']['guide_bottom']}</span><span data-lang="zh">{T['zh']['guide_bottom']}</span> ↗</a></p>

  <footer>
    <span data-lang="ko">{T['ko']['footer']}</span>
    <span data-lang="en">{T['en']['footer']}</span>
    <span data-lang="ja">{T['ja']['footer']}</span>
    <span data-lang="zh">{T['zh']['footer']}</span>
    <span class="upd"><span data-lang="ko">{T['ko']['updated']}</span><span data-lang="en">{T['en']['updated']}</span><span data-lang="ja">{T['ja']['updated']}</span><span data-lang="zh">{T['zh']['updated']}</span></span>
  </footer>
</div>

<script>
(function () {{
  var TITLES = {titles_json};
  var DESCS = {descs_json};
  var md = document.querySelector('meta[name="description"]');
  var buttons = document.querySelectorAll('[data-set-lang]');
  function apply(lang) {{
    document.documentElement.setAttribute('data-active-lang', lang);
    document.documentElement.setAttribute('lang', {{ko:'ko',en:'en',ja:'ja',zh:'zh-Hant'}}[lang]);
    if (TITLES[lang]) document.title = TITLES[lang];
    if (md && DESCS[lang]) md.setAttribute('content', DESCS[lang]);
    buttons.forEach(function (b) {{
      b.setAttribute('aria-pressed', b.getAttribute('data-set-lang') === lang ? 'true' : 'false');
    }});
    try {{ localStorage.setItem('hdw-lang', lang); }} catch (e) {{}}
  }}
  buttons.forEach(function (b) {{
    b.addEventListener('click', function () {{ apply(b.getAttribute('data-set-lang')); }});
  }});
  var saved = null;
  try {{ saved = localStorage.getItem('hdw-lang'); }} catch (e) {{}}
  if (!saved) {{
    var n = (navigator.language || 'ko').toLowerCase();
    if (n.indexOf('ja') === 0) saved = 'ja';
    else if (n.indexOf('zh') === 0) saved = 'zh';
    else if (n.indexOf('ko') === 0) saved = 'ko';
    else saved = 'en';
  }}
  apply(saved);
}})();
</script>
</body>
</html>
"""


def build_geojson():
    feats = []
    feats.append({
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [127.002213, 37.541153]},
        "properties": {
            "role": "start",
            "name": "한강진역 2번 출구",
            "name:en": "Hangangjin Station Exit 2",
            "name:ja": "漢江鎮駅2番出口",
            "name:zh-Hant": "漢江鎮站2號出口",
            "description": "Line 6. Walking start of the Hannam-dong design walk.",
            "order": 0,
        },
    })
    for s in STOPS:
        feats.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [s["lon"], s["lat"]]},
            "properties": {
                "role": "stop",
                "order": int(s["num"]),
                "name": s["place"],
                "name:ko": s["name"]["ko"],
                "name:en": s["name"]["en"],
                "name:ja": s["name"]["ja"],
                "name:zh-Hant": s["name"]["zh"],
                "category": s["cat"]["en"],
                "address": s["addr_ld"][0] + ", " + s["addr_ld"][1] + ", " + s["addr_ld"][2] + " " + s["addr_ld"][3],
                "address:ko": s["addr"]["ko"],
                "opening_hours": s["hours"]["en"],
                "phone": s["phone"],
                "website": (s["links"][0][1] if s["links"] else ""),
                "google_maps": s["maps"],
                "description": s["desc"]["en"],
                "coordinate_source": "Google Maps listing" if s["num"] == "06" else "Korean public commercial data (소상공인 상가정보) / Google Maps listing",
            },
        })
    feats.append({
        "type": "Feature",
        "geometry": {"type": "LineString", "coordinates": [list(p) for p in [
            (127.002213, 37.541153), (127.002987, 37.543968), (127.003740, 37.542560),
            (127.003263, 37.542283), (127.002758, 37.543086), (127.003463, 37.542905),
            (127.002884, 37.543524)]]
            },
        "properties": {
            "role": "schematic_connector",
            "name": "Hannam-dong Design Walk — schematic connector",
            "note": "Straight connectors between stops, drawn for orientation only. Not a turn-by-turn route. OSRM foot profile measured about 917 m / 12 min for this sequence on 2026-12-16.",
            "distance_m": 917,
            "walk_min": 12,
        },
    })
    return {
        "type": "FeatureCollection",
        "name": "hannam-design-walk",
        "title": "Hannam-dong Design Walk (Seoul) — 6 stops, about 1 km",
        "description": "A short design walk in Hannam-dong, Seoul: Hangangjin Stn Exit 2 → Archivist → Nothing Written → RECTO → SCHO → Forget Me Not Sweets → Collection Voyageuse. Coordinates from public commercial data and map listings, checked 2026-12-16. Hours change; confirm with each shop.",
        "license": "Data compiled by Collection Voyageuse (studio HJRK), 2026-12-16. Contains information derived from OpenStreetMap contributors (ODbL 1.0) for the station location and route measurement.",
        "attribution": "© OpenStreetMap contributors, ODbL 1.0 — https://www.openstreetmap.org/copyright",
        "features": feats,
    }


def refresh_jeju_subset(html_text):
    """Jeju Myeongjo(제주명조) — studiohjrk.com이 쓰는 한글 명조체.
    fonts/JejuMyeongjo.woff(전체 폰트, 로컬 보관·레포 미포함)가 있으면
    이 페이지에 실제로 나오는 글자만 잘라 fonts/jeju-myeongjo-subset.woff2 로 다시 저장한다."""
    src = os.path.join(HERE, "fonts", "JejuMyeongjo.woff")
    out = os.path.join(HERE, "fonts", "jeju-myeongjo-subset.woff2")
    if not os.path.exists(src):
        return "Jeju Myeongjo source font not found — kept existing subset"
    try:
        from fontTools import subset
    except ImportError:
        return "fontTools not installed — kept existing subset"
    chars = "".join(sorted({c for c in html_text if ord(c) >= 32}))
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    font = subset.load_font(src, opts)
    ss = subset.Subsetter(options=opts)
    ss.populate(text=chars)
    ss.subset(font)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subset.save_font(font, out, opts)
    font.close()
    # ASCII + Latin-1 + Greek/Cyrillic basics for safety (covered by chars from html above)
    return f"Jeju Myeongjo subset refreshed: {os.path.getsize(out)//1024} KB ({len(chars)} chars)"


if __name__ == "__main__":
    html_text = build_html()
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_text)
    with open(os.path.join(HERE, "hannam-design-walk.geojson"), "w", encoding="utf-8") as f:
        json.dump(build_geojson(), f, ensure_ascii=False, indent=2)
    extra_pages = ["guide.html", "collection.html", "trade.html"]
    subset_src = html_text
    for page in extra_pages:
        page_path = os.path.join(HERE, page)
        if os.path.exists(page_path):
            subset_src += "\n" + open(page_path, encoding="utf-8").read()
    print("wrote index.html, hannam-design-walk.geojson")
    print(refresh_jeju_subset(subset_src))
