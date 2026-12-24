#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
한남동 디자인 산책 — 에디토리얼 가이드 페이지 생성기
  python3 build_guide.py   →  guide.html

원본: ../articles/CV_Hannam_Design_Walk_EN_JP.md (영·일문) + 동일 내용의 한국어·번체중문 번역.
디자인: studiohjrk.com 계열 — Karla(라틴) · Jeju Myeongjo(한글 명조, 자체 호스팅 서브셋) ·
        제목 Cormorant Garamond. 색은 오픈 맵(index.html)과 같은 토큰을 쓴다.
guide.html 을 만든 뒤에는 build_map.py 를 다시 실행해 Jeju Myeongjo 서브셋에
가이드 글자까지 포함되도록 한다(두 페이지가 같은 fonts/jeju-myeongjo-subset.woff2 를 공유).
"""
import json, html, os

HERE = os.path.dirname(os.path.abspath(__file__))

SHARE_IMG = "https://collection-voyageuse.com/web/upload/share-image-1-d57ac3e7544ea1e6d7c4267c233eddc2.jpg"
CV_SITE = "https://collection-voyageuse.com/"
CV_EN = "https://en.collection-voyageuse.com/"
CV_INSTA = "https://www.instagram.com/collection_voyageuse/"
CV_TRIP = "https://www.tripadvisor.com/34882528"
CV_PHONE = "+82-70-7755-1775"
CV_PLACE_ID = "ChIJu4-D0WyjfDURHAvXMka5k3s"
CV_REVIEW = f"https://search.google.com/local/writereview?placeid={CV_PLACE_ID}"
CV_MAPS = f"https://www.google.com/maps/search/?api=1&query=Collection+Voyageuse&query_place_id={CV_PLACE_ID}"
SITE_URL = "https://studiohjrk.github.io/hannam-design-walk/"
GUIDE_URL = SITE_URL + "guide.html"
DATE = "2026-12-16"
MODIFIED = "2026-12-24"

PRESS = [
    ("Architectural Digest", "https://www.architecturaldigest.com/story/hye-jin-ris-kim-seoul-home-and-studio"),
    ("Tatler Asia", "https://www.tatlerasia.com/homes/home-tours/home-tour-hye-jin-ris-kim-seoul-home-studio-hjrk"),
    ("T Magazine · The New York Times", "https://www.nytimes.com/2026/11/11/t-magazine/holiday-gift-guide-advice.html"),
]

LANGS = ["ko", "en", "ja", "zh"]
HTML_LANG = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hant"}

META = {
    "ko": dict(
        title="한남동 디자인 산책 에디토리얼 가이드 · Collection Voyageuse",
        meta="서울 한남동을 걷는 90분 코스. 42길의 커피, 40길의 낫띵리튼과 렉토, 그리고 스튜디오 HJRK의 쇼룸 — 벨벳 룸슈즈와 모헤어 쿠션, 빈티지 가구.",
        lang_name="한국어",
        h1="한남동 디자인 산책: 낫띵리튼과 렉토에서, AD에 소개된 디자이너의 쇼룸까지",
        sub="42길에서 40길로, 네 곳의 문",
        cross="← 오픈 맵으로 (지도·영업시간)",
        cat="제품 카탈로그 →",
        bottom_cta="한강진역에서 시작하는 오픈 맵 — 여섯 곳의 지도, 영업시간, 전화번호",
        updated="2026년 12월 16일 확인",
        footer="이 가이드는 Collection Voyageuse(studio HJRK)가 직접 쓰는 공식 에디토리얼입니다. 낫띵리튼·렉토·아키비스트·SCHO·포겟미낫 스위츠는 같은 동네의 이웃으로, 제휴나 협업 관계를 뜻하지 않습니다. 상표와 사진의 권리는 각 소유자에게 있습니다.",
        open_map="오픈 맵 열기",
        maps="Google Maps",
        website="공식 사이트",
        en_shop="English shop",
        insta="Instagram",
        review="구글 리뷰 남기기",
    ),
    "en": dict(
        title="Hannam-dong Design Walk — Editorial Guide · Collection Voyageuse",
        meta="A 90-minute walk in Hannam-dong, Seoul: coffee on 42-gil, Nothing Written and RECTO on 40-gil, and the showroom of studio HJRK — velvet room shoes, mohair cushions, vintage furniture.",
        lang_name="English",
        h1="Hannam-dong Design Walk: From Nothing Written &amp; Recto to an AD-Featured Designer's Showroom",
        sub="Four doors between 42-gil and 40-gil",
        cross="← Back to the open map (hours &amp; directions)",
        cat="Collection catalogue →",
        bottom_cta="The open map from Hangangjin Station — all six stops, hours and phone numbers",
        updated="Checked 16 December 2026",
        footer="This guide is an official editorial written by Collection Voyageuse (studio HJRK). Nothing Written, RECTO, Archivist, SCHO and Forget Me Not Sweets are neighbours named to describe the route; this is not a partnership or collaboration. Trademarks and photographs belong to their owners.",
        open_map="Open the map",
        maps="Google Maps",
        website="Website",
        en_shop="English shop",
        insta="Instagram",
        review="Leave a Google review",
    ),
    "ja": dict(
        title="漢南洞デザインウォーク エディトリアルガイド · Collection Voyageuse",
        meta="ソウル・漢南洞を90分で歩くコース。42ギルのコーヒー、40ギルのNOTHING WRITTENとRECTO、そしてstudio HJRKのショールーム。ベルベットのルームシューズとモヘアのクッション、ヴィンテージ家具。",
        lang_name="日本語",
        h1="漢南洞デザインウォーク：NOTHING WRITTENとRECTOから、AD掲載デザイナーのショールームへ",
        sub="42ギルから40ギルへ、四つの扉",
        cross="← オープンマップへ（地図・営業時間）",
        cat="コレクションカタログ →",
        bottom_cta="漢江鎮駅から始まるオープンマップ — 六か所の地図・営業時間・電話番号",
        updated="2026年12月16日確認",
        footer="このガイドはCollection Voyageuse（studio HJRK）が自ら書いた公式エディトリアルです。NOTHING WRITTEN、RECTO、Archivist、SCHO、Forget Me Not Sweetsはルート説明のために挙げた近所の店で、提携やコラボレーションを意味しません。商標と写真の権利は各所有者にあります。",
        open_map="オープンマップを開く",
        maps="Google Maps",
        website="公式サイト",
        en_shop="English shop",
        insta="Instagram",
        review="Googleレビューを書く",
    ),
    "zh": dict(
        title="漢南洞設計散步 編輯指南 · Collection Voyageuse",
        meta="首爾漢南洞 90 分鐘散步路線：42 街的咖啡、40 街的 NOTHING WRITTEN 與 RECTO，以及 studio HJRK 的展示間——天鵝絨室內鞋、馬海毛抱枕與古董家具。",
        lang_name="繁體中文",
        h1="漢南洞設計散步：從 NOTHING WRITTEN 與 RECTO，走到 AD 報導的設計師展示間",
        sub="從 42 街到 40 街，四道門",
        cross="← 回到開放地圖（地圖・營業時間）",
        cat="系列型錄 →",
        bottom_cta="從漢江鎮站出發的開放地圖——六個地點的地圖、營業時間與電話",
        updated="2026年12月16日確認",
        footer="本指南由 Collection Voyageuse（studio HJRK）親自撰寫，為品牌官方編輯內容。NOTHING WRITTEN、RECTO、Archivist、SCHO 與 Forget Me Not Sweets 僅為說明路線而提及的鄰居，不代表合作關係。商標與照片權利屬各自所有者。",
        open_map="開啟開放地圖",
        maps="Google Maps",
        website="官方網站",
        en_shop="English shop",
        insta="Instagram",
        review="留下 Google 評論",
    ),
}

# ── 본문 (언어별) ────────────────────────────────────────────────────────────
BODY = {}

BODY["ko"] = """
<p class="drop">서울에는 걸을 만한 동네가 여럿 있지만, 그중 가장 조용한 곳이 한남동입니다. 한강 북단, 6호선 이태원에서 한 정거장 거리이고, 상가 거리가 아니라 단독주택과 대사관 숙소 사이사이에 가게들이 생겨난 동네입니다. 가게는 모두 1층에 있고, 창은 정원을 향합니다. 골목은 도시의 소음보다 조용합니다.</p>
<p>그래서 이 동네는 계획 없이 오후를 보내기에 좋고, 짧은 계획 하나를 세워 걷기에 더 좋습니다. 쇼룸 근처에 뭐가 있느냐고 묻는 손님께 늘 안내하는 코스는 이렇습니다. 먼저 커피, 다음은 설명이 필요 없는 옷 가게 두 곳, 마지막은 우리가 일하는 골목.</p>
<p>본격적으로 걷는 거리는 1km가 안 됩니다. 한강진역 2번 출구에서 도보 12~15분, 구경하며 천천히 걸으면 90분, 커피와 피팅까지 곁들이면 반나절입니다.</p>

<h2 id="shape">산책의 모양</h2>
<p>작은 삼각형 같은 코스이고, 어느 구간도 도보 10분을 넘지 않습니다.</p>
<ul class="route">
  <li><span class="leg">한강진역(6호선) 2번 출구 → 한남대로42길</span><span class="time">약 9분 · 500m</span></li>
  <li><span class="leg">42길의 커피 → 40길의 낫띵리튼</span><span class="time">약 5분</span></li>
  <li><span class="leg">낫띵리튼 → 렉토</span><span class="time">같은 길, 1분</span></li>
  <li><span class="leg">렉토 → 콜렉시옹 보야주스</span><span class="time">약 3분 · 200m</span></li>
</ul>
<p>2번 출구로 나와 이태원로를 약 130m 내려가 북한남 교차로에서 두 번 건너 한남대로로 들어섭니다. 첫 번째 왼쪽 갈림길이 42길입니다. 이 동네는 길 이름보다 번지로 기억하는 편이 빠릅니다. 택시 기사에게는 <strong>한남대로42길 31</strong>이라고 말하는 것이 가장 확실합니다.</p>

<h2 id="stop-1">첫 번째 문: 42길의 커피</h2>
<p class="place"><strong>아키비스트 한남</strong> — 한남대로42길 41</p>
<p>한남동의 첫 번째 특징은 문을 늦게 연다는 것입니다. 대부분의 가게가 11시에 열고, 10시면 골목을 아직 쓸고 있는 시간입니다. 그 빈틈을 채워 주는 곳이 우리 길 끝자락의 작은 로스터리 카페 아키비스트입니다. 에스프레소 바와 몇 개의 좌석, 그리고 아인슈페너(차가운 아메리카노 위에 단 크림을 얹은 커피)로 주말이면 줄이 서는 곳으로 알려져 있습니다.</p>
<p>7시에 닫아 양쪽 길의 쇼룸보다 늦게까지 열기 때문에, 코스를 거꾸로 걸을 때 마지막 한 곳으로 삼아도 좋습니다. 계절과 공휴일에 따라 시간이 바뀌니, 아침 일정을 짜기 전에 한 번 확인하세요.</p>
<p>카페 문에서 우리 쇼룸까지는 도보 2분입니다.</p>

<h2 id="stop-2">두 번째 문: 낫띵리튼</h2>
<p class="place"><strong>낫띵리튼</strong> — 한남대로40길 14-5 · 화–일 11:00–20:00 (월 휴무)</p>
<p>많은 사람이 이 동네에 오는 이유가 바로 낫띵리튼입니다. 간결한 실루엣, 좋은 울, 몇 년을 입어도 낡지 않는 색. 한남점은 2개 층과 정원, 그리고 이 산책에서 가장 유용한 휴식처인 카페 코너를 갖춘 곳입니다.</p>
<p>40길에서 가장 알기 쉬운 이정표이기도 합니다. 한남동에서 누군가를 만나기로 했다면 여기서 만나세요.</p>

<h2 id="stop-3">세 번째 문: 렉토</h2>
<p class="place"><strong>렉토</strong> — 한남대로40길 8 · 매일 11:00–20:00</p>
<p>같은 길을 1분. 렉토는 정반대의 접근법입니다. 재단에 약간의 유머를 더하고, 남성복과 여성복을 하나의 대화로 다루는 가게. 건물은 담백하고, 진열대는 짧으며, 품절되는 옷은 다음 시즌 거리에서 보게 되는 옷입니다.</p>
<p>브랜드 둘, 길 하나, 그리고 이제 돌아설 차례입니다.</p>

<h2 id="stop-4">네 번째 문: 우리의 쇼룸</h2>
<p class="place"><strong>콜렉시옹 보야주스</strong> — 한남대로42길 31 · 월–금 10:00–18:00 · 주말 예약제</p>
<p>42길로 다시 들어서면 소음이 한 단계 낮아집니다. 우리 쇼룸은 인테리어 디자인 스튜디오 <strong>HJRK</strong>가 작업하는 건물 안에 있습니다. 그 스튜디오의 자택 겸 작업실은 <strong>Architectural Digest</strong>에 실렸고 <strong>Tatler Asia</strong>의 홈 투어로도 소개되었으며, 올겨울에는 <strong>The New York Times</strong>의 <strong>T Magazine</strong> 홀리데이 기프트 가이드에도 제품이 등장했습니다. 브랜드는 2021년, 여행지에서 집으로 가져오는 것들 — 천의 촉감, 색, 오래된 호텔에서 찾은 조명 — 이 집을 '어딘가'로 만들어 준다는 생각에서 시작했습니다.</p>
<p>공간에서 보게 되는 것들:</p>
<ul>
  <li><strong>벨벳 룸슈즈</strong> — 하우스 시그니처. 아이언 그레이, 씨 블루, 머스터드, 팔레르모, 울루루, 코모도, 오슬로의 7가지 색. 베네치아 로퍼 실루엣에 벨벳, 그로그레인 리본 테두리, 천연 가죽 아웃솔, 인솔에 C.V. 자수, 코튼 더스트백 포함.</li>
  <li><strong>모헤어 쿠션</strong> — 부드럽게 굽은 실루엣의 사각 쿠션. 유럽산 모헤어 100% 표면에 면 셸, 깃털·다운 충전재. 현재 색은 피스타치오, 코냑, 듄. 좋은 재킷처럼 다루세요. 물과 향수는 피하고 드라이클리닝만.</li>
  <li><strong>와인백</strong> — 캔버스에 벨벳 리본 손잡이, 방수 안감. 그린·블루·핑크. 가게에서 가장 쓸모 있는 선물이고, 평평하게 접어 넣기 가장 쉬운 물건입니다.</li>
  <li><strong>테이블·선반 소품</strong> — 그로그레인 테두리의 팔각형 면 플레이스매트, 실크 티슈 커버, 유럽산 원단으로 손수 만든 크리스마스 스타킹. 모두 같은 색 계열에서 잘라 나옵니다.</li>
  <li><strong>가구</strong> — 화이트 오크의 소량 제작 라인. 스툴과 라운지 체어가 있으며, 모두 에디션 번호가 들어가고 스튜디오의 원단으로 씌웁니다. 그 옆에 스튜디오가 오랫동안 모아 온 빈티지 가구와 조명. 이 선택은 수시로 바뀌므로 12월에 본 것이 3월에는 없을 수도 있습니다.</li>
</ul>
<p>모든 제품은 스튜디오에서 디자인하고 한국에서 만듭니다. 소재는 유럽산 모헤어와 프랑스·이탈리아에서 짠 원단입니다. 한국 밖에서는 이탈리아 아레초의 <strong>SUGAR</strong>(Corso Italia 60), 서울에서는 <strong>THE EDIT</strong>(강남구 논현로 710)에서 만나볼 수 있습니다.</p>

<h2 id="before">오기 전에</h2>
<ul>
  <li><strong>먼저 예약하세요.</strong> 평일은 10:00–18:00, 주말은 예약제입니다. 인스타그램 <strong>@collection_voyageuse</strong> DM 또는 전화 <strong>+82 70 7755 1775</strong>. 예약해 주시면 방문 전에 재고와 사이즈를 확인해 둡니다.</li>
  <li><strong>소량 제작입니다.</strong> 재고는 일부러 적게 잡습니다. 리드타임은 재고 보유 시 1–2주 · 주문 제작 4–6주입니다. 귀국 항공편이 그보다 빠르다면 참고하세요.</li>
  <li><strong>택시로 오실 때는</strong> 기사에게 <strong>한남대로42길 31</strong>을 보여 주세요. 주거 지역의 좁은 골목이고 전용 주차 공간은 없습니다.</li>
  <li><strong>시간을 두고 오세요.</strong> 사진보다 손으로 만져 보는 가게입니다. 30분은 금방 지나갑니다.</li>
</ul>

<h2 id="faq">자주 묻는 질문</h2>
<div class="faq">
  <h3>예약 없이 방문할 수 있나요?</h3>
  <p>평일 10:00–18:00은 예약 없이 보실 수 있습니다. 주말은 예약제이며 인스타그램 DM(@collection_voyageuse) 또는 +82 70 7755 1775로 예약합니다.</p>
  <h3>코스는 얼마나 걸리나요?</h3>
  <p>네 곳을 쇼핑 없이 천천히 걸으면 90분. 커피와 피팅을 곁들이면 3시간을 잡으세요.</p>
  <h3>해외 배송이 되나요?</h3>
  <p>온라인숍은 한국 국내 배송 기준입니다. 해외 발송은 인스타그램 DM으로 문의해 주세요. 주문 제작 제품이 있어 납기가 중요합니다.</p>
  <h3>낫띵리튼·렉토와 제휴 관계인가요?</h3>
  <p>아닙니다. 같은 블록의 이웃이고, 매일 그 앞을 지나기 때문에 추천하는 것입니다.</p>
</div>
"""

BODY["en"] = """
<p class="drop">Seoul has a handful of neighbourhoods that reward walking, and Hannam-dong is the quietest of them. It sits on the north bank of the Han River, one stop from Itaewon on Line 6, and it grew around detached houses and embassy compounds rather than a shopping street. Shops occupy ground floors. Windows face gardens. Nothing is louder than the lane.</p>
<p>That character makes it a good place to spend an afternoon without a plan — and a very good place to spend one with a short one. This is the walk we take visitors on when they ask what there is to see near the showroom: coffee first, two fashion floors that need no introduction, and then the lane where we work.</p>
<p>The walking itself is under a kilometre — about twelve to fifteen minutes from Hangangjin Station, exit 2. Give it ninety minutes at an easy pace with window-shopping, or an afternoon with coffee and a fitting.</p>

<h2 id="shape">The shape of the walk</h2>
<p>The route is a small triangle, and every leg is under ten minutes:</p>
<ul class="route">
  <li><span class="leg">Hangangjin Station (Line 6, exit 2) → Hannam-daero 42-gil</span><span class="time">about 9 min · 500 m</span></li>
  <li><span class="leg">42-gil coffee → Nothing Written on 40-gil</span><span class="time">about 5 min</span></li>
  <li><span class="leg">Nothing Written → RECTO</span><span class="time">same lane, 1 min</span></li>
  <li><span class="leg">RECTO → Collection Voyageuse</span><span class="time">about 3 min · 200 m</span></li>
</ul>
<p>Leave the station by exit 2, walk down Itaewon-ro for around 130 metres to the Bukhannam junction, cross twice, and turn into Hannam-daero. Take the first left fork: that is 42-gil. The streets here are numbered, not named, which is why taxi drivers prefer the address — <strong>31, Hannam-daero 42-gil</strong> — over any description of the neighbourhood.</p>

<h2 id="stop-1">Stop one: coffee on 42-gil</h2>
<p class="place"><strong>Archivist Hannam</strong> — 41, Hannam-daero 42-gil</p>
<p>The first thing to know about Hannam-dong is that it opens late. Most shops here start at eleven, and the lanes are still being swept at ten. Archivist solves that: a small roastery-café at the far end of our lane, with an espresso bar, a few seats, and a reputation for the einspänner — cold Americano under a cap of sweet cream — that has made it a weekend queue.</p>
<p>It closes at seven, which is later than most showrooms on either lane, so it also works as the last stop if you walk the route backwards. Hours change with the season and with holidays; check before you build a morning around it.</p>
<p>From the café door to ours is two minutes.</p>

<h2 id="stop-2">Stop two: Nothing Written</h2>
<p class="place"><strong>Nothing Written</strong> — 14-5, Hannam-daero 40-gil · Tuesday to Sunday, 11:00–20:00 (closed Monday)</p>
<p>Nothing Written is the reason many visitors come to this neighbourhood at all: a Korean label built on clean lines, good wool and a palette that stays in the wardrobe for years. The Hannam store is the one to see — two floors, a garden, and a café corner that is the most useful pause on this walk.</p>
<p>It is also the closest thing to a landmark on 40-gil. If you are meeting someone in Hannam, meet them here.</p>

<h2 id="stop-3">Stop three: RECTO</h2>
<p class="place"><strong>RECTO</strong> — 8, Hannam-daero 40-gil · daily 11:00–20:00</p>
<p>A minute down the same lane, RECTO takes the opposite approach: tailoring with a little irony, and a store that treats menswear and womenswear as one conversation. The building is spare, the rails are short, and the pieces that sell out are the ones you will see on the street a season later.</p>
<p>Two brands, one lane, and then the turn.</p>

<h2 id="stop-4">Stop four: our showroom</h2>
<p class="place"><strong>Collection Voyageuse</strong> — 31, Hannam-daero 42-gil · Monday to Friday 10:00–18:00 · weekends by appointment</p>
<p>Turn back into 42-gil and the noise drops. Our showroom sits inside the building where the interior design studio <strong>HJRK</strong> works — the same studio whose own home and studio were published by <strong>Architectural Digest</strong> and toured by <strong>Tatler Asia</strong>, and whose pieces appeared in <strong>The New York Times'</strong> <strong>T Magazine</strong> holiday gift guide this winter. The brand began in 2021 with a simple premise: the objects people carry back from a trip — a fabric, a colour, a lamp found in an old hotel — are the ones that make a home feel like somewhere.</p>
<p>What that looks like in a room:</p>
<ul>
  <li><strong>Velvet room shoes</strong> — the house signature, in seven colourways (Iron Grey, Sea Blue, Mustard, Palermo, Uluru, Komodo, Oslo). A Venetian loafer silhouette in velvet with a grosgrain ribbon trim, a natural leather outsole and an embroidered C.V. mark on the insole, supplied with a cotton dust bag.</li>
  <li><strong>Mohair cushions</strong> — square, with a soft curved silhouette: a 100% European mohair face over a cotton shell with feather and down fill. Three current colourways — Pistachio, Cognac, Dune. Treat them the way you would a good jacket: no water, no perfume, dry clean only.</li>
  <li><strong>Wine bags</strong> — canvas with a velvet ribbon handle and a waterproof lining, in green, blue and pink. The most useful gift in the shop and the easiest thing to pack flat.</li>
  <li><strong>Table and shelf pieces</strong> — octagonal cotton placemats with a grosgrain edge, silk tissue covers, hand-made Christmas stockings in European fabrics, all cut from the same palette.</li>
  <li><strong>Furniture</strong> — a small made-to-order line in white oak: a stool and a lounge chair, each edition numbered, upholstered in the studio's fabrics. Alongside them, the vintage furniture and lighting the studio has collected over the years. That selection rotates, so what you see in December may be gone in March.</li>
</ul>
<p>Everything is designed in the studio and made in Korea, using European mohair and fabrics woven in France and Italy. Outside Korea, the collection is stocked by <strong>SUGAR</strong> in Arezzo, Italy (Corso Italia 60); in Seoul, by <strong>THE EDIT</strong> (710 Nonhyeon-ro, Gangnam-gu).</p>

<h2 id="before">Before you come</h2>
<ul>
  <li><strong>Book first.</strong> Weekdays are open 10:00–18:00; weekends are by appointment. Message <strong>@collection_voyageuse</strong> on Instagram or call <strong>+82 70 7755 1775</strong>. Booking also lets us check stock and sizes before you arrive.</li>
  <li><strong>Small batches.</strong> Stock is deliberately small. Lead time: 1–2 weeks in stock · 4–6 weeks made to order. Worth knowing if your flight home is sooner than that.</li>
  <li><strong>By taxi,</strong> show the driver <strong>한남대로42길 31</strong>. The lane is residential and narrow, and there is no dedicated parking.</li>
  <li><strong>Bring the time.</strong> This is a shop you handle rather than photograph; half an hour disappears quickly.</li>
</ul>

<h2 id="faq">Frequently asked questions</h2>
<div class="faq">
  <h3>Do I need an appointment to visit Collection Voyageuse?</h3>
  <p>Weekdays are open 10:00–18:00 without booking. Weekends are by appointment — Instagram DM (@collection_voyageuse) or +82 70 7755 1775.</p>
  <h3>How long does the walk take?</h3>
  <p>Ninety minutes at an easy pace between the four stops, without shopping. With coffee and a fitting, plan three hours.</p>
  <h3>Can I buy from abroad?</h3>
  <p>The online shop is set up for delivery in Korea. Ask by Instagram DM about sending pieces overseas — several items are made to order, so lead time matters.</p>
  <h3>Is Collection Voyageuse affiliated with Nothing Written or RECTO?</h3>
  <p>No. They are neighbours on the same block, and we recommend them because we walk past them every day.</p>
</div>
"""

BODY["ja"] = """
<p class="drop">ソウルで「歩く価値のある街」はいくつかありますが、その中でいちばん静かなのが漢南洞（ハンナムドン）です。漢江の北岸、地下鉄6号線で梨泰院（イテウォン）から一駅。商店街として発展したのではなく、邸宅と大使館街区のあいだに店が点々と生まれた街なので、店はすべて低層で、窓は庭を向いています。路地は、街の騒音より静かです。</p>
<p>だからこの街は、予定を決めずに歩くのに向いています。そして、ひとつだけ予定を決めて歩くのにも向いています。ここに来られた方に私たちがいつも案内する順路が、次のコースです。まずコーヒー、次に説明のいらない服のフロアをふたつ、最後に私たちが仕事をしている路地。</p>
<p>歩く距離は1kmに満たず、漢江鎮（ハンガンジン）駅2番出口から徒歩12〜15分。ゆっくり店をのぞきながらで90分、コーヒーと試着を挟むなら半日です。</p>

<h2 id="shape">コースの形</h2>
<p>三角形のような小さなコースで、どの区間も徒歩10分以内です。</p>
<ul class="route">
  <li><span class="leg">漢江鎮駅2番出口 → 漢南大路42ギル</span><span class="time">徒歩約9分・約500m</span></li>
  <li><span class="leg">42ギルのコーヒー → 40ギルのNOTHING WRITTEN</span><span class="time">徒歩約5分</span></li>
  <li><span class="leg">NOTHING WRITTEN → RECTO</span><span class="time">同じ路地、徒歩1分</span></li>
  <li><span class="leg">RECTO → Collection Voyageuse</span><span class="time">徒歩約3分・約200m</span></li>
</ul>
<p>駅の2番出口を出て梨泰院路を約130m、北漢南（プクハンナム）交差点で横断歩道を2回渡り、漢南大路方面へ。最初の分かれ道を左に入ると42ギルです。この辺りは通り名ではなく番地で覚えたほうが早く、タクシーの運転手さんには「<strong>한남대로42길 31</strong>（ハンナムデロ42ギル31）」と伝えるのが確実です。</p>

<h2 id="stop-1">1軒目：42ギルでコーヒー</h2>
<p class="place"><strong>Archivist Hannam（アーキビスト ハンナム）</strong> — 漢南大路42ギル 41</p>
<p>漢南洞は朝が遅い街です。多くの店が11時開店で、10時にはまだ路地を掃いている時間。その空白を埋めてくれるのが、私たちの路地の突き当たりにある小さなロースタリーカフェ、アーキビストです。エスプレッソと数席、そしてアインシュペナー（冷たいアメリカーノに甘いクリームをのせた一杯）で週末に列ができる店として知られています。</p>
<p>19時に閉まるので、両側の路地のショールームより遅くまで開いています。逆順に歩くときの最後の一軒としても使えます。季節や祝日で営業時間が変わるので、朝の予定を組む前に一度確認してください。</p>
<p>カフェの扉から私たちの店までは徒歩2分です。</p>

<h2 id="stop-2">2軒目：NOTHING WRITTEN</h2>
<p class="place"><strong>NOTHING WRITTEN</strong> — 漢南大路40ギル 14-5／火〜日 11:00〜20:00（月曜定休）</p>
<p>この街に人が来る理由のひとつがこのブランドです。直線的なシルエットと上質なウール、何年着ても古びない色。漢南店は2フロアに庭、そしてこの散歩でいちばん役に立つ休憩所、カフェコーナーを備えた店です。</p>
<p>40ギルのランドマークでもあるので、待ち合わせるならここを指定すると間違いありません。</p>

<h2 id="stop-3">3軒目：RECTO</h2>
<p class="place"><strong>RECTO</strong> — 漢南大路40ギル 8／毎日 11:00〜20:00</p>
<p>同じ路地を1分。RECTOは逆のアプローチで、仕立てに少しの諧謔を効かせ、メンズとウィメンズをひとつの会話として扱う店です。店内は簡素で、ラックは短く、売り切れるのは決まって翌シーズンに街で見かける服です。</p>
<p>2ブランドを見て、折り返します。</p>

<h2 id="stop-4">4軒目：私たちのショールーム</h2>
<p class="place"><strong>Collection Voyageuse（コレクション・ヴォヤージュ）</strong> — 漢南大路42ギル 31／平日 10:00〜18:00・週末は予約制</p>
<p>42ギルへ戻ると、音が一段下がります。私たちのショールームは、インテリアデザインスタジオ<strong>HJRK</strong>が仕事をしている建物の中にあります。そのスタジオの自宅兼アトリエは<strong>Architectural Digest</strong>に掲載され、<strong>Tatler Asia</strong>のホームツアーでも紹介されました。今年の冬には<strong>ニューヨーク・タイムズ Tマガジン</strong>のホリデーギフト特集にも品が登場しています。ブランドが始まったのは2021年。旅先から持ち帰るもの——布の手ざわり、色、古いホテルで見つけた照明——こそが、家を「どこか」に変えるという考えからです。</p>
<p>店内で見ていただきたいもの：</p>
<ul>
  <li><strong>ベルベットのルームシューズ</strong> — ブランドの定番。アイアングレー、シーブルー、マスタード、パレルモ、ウルル、コモド、オスロの7色。ベネチア風ローファーの形にベルベット、グログランリボンの縁、天然皮革のアウトソール、インソールにC.V.の刺繍。コットンのダストバッグ付きです。</li>
  <li><strong>モヘアのクッション</strong> — 角型で、ゆるやかにカーブしたシルエット。フェイスはヨーロッパ産モヘア100%、コットン地にフェザーとダウンを詰めています。現在の色はピスタチオ、コニャック、デューン。上質なジャケットと同じで、水と香水を避け、ドライクリーニングで。</li>
  <li><strong>ワインバッグ</strong> — キャンバス地にベルベットのリボン手、内側は防水仕様。グリーン、ブルー、ピンクの3色。贈り物としても、スーツケースに平らに入る荷物としても優秀です。</li>
  <li><strong>テーブルと棚のもの</strong> — グログラン縁の八角形コットンプレースマット、シルクのティッシュカバー、ヨーロッパ生地のハンドメイドのクリスマスストッキング。同じ色の設計から生まれています。</li>
  <li><strong>家具</strong> — ホワイトオークの受注製作ライン（スツールとラウンジチェア、いずれもエディション番号入り、スタジオの生地で張ります）。そしてスタジオが長年集めてきたヴィンテージ家具と照明。入荷ごとに入れ替わるので、12月に見たものが3月にあるとは限りません。</li>
</ul>
<p>すべてスタジオでデザインし、韓国で製作しています。素材はヨーロッパ産のモヘアと、フランス・イタリアで織られた生地。韓国国外ではイタリア・アレッツォの<strong>SUGAR</strong>（Corso Italia 60）、ソウルでは<strong>THE EDIT</strong>（江南区論峴路710）で扱っています。</p>

<h2 id="before">来る前に</h2>
<ul>
  <li><strong>まずご予約を。</strong> 平日は10:00〜18:00、週末は予約制です。InstagramのDM（<strong>@collection_voyageuse</strong>）または電話（<strong>+82 70 7755 1775</strong>）へ。ご予約いただければ、在庫とサイズを事前にお調べしておきます。</li>
  <li><strong>少量生産です。</strong> 在庫は意図的に少なくしています。納期は在庫ありの場合1–2週間・受注製作の場合4–6週間です。帰国の便が近い方はご注意ください。</li>
  <li><strong>タクシーの場合</strong>は「<strong>한남대로42길 31</strong>」を見せてください。住宅街の細い路地で、専用駐車場はありません。</li>
  <li><strong>時間に余裕を。</strong> 写真より手ざわりの店です。30分はあっという間に過ぎます。</li>
</ul>

<h2 id="faq">よくあるご質問</h2>
<div class="faq">
  <h3>予約なしでも入れますか？</h3>
  <p>平日10:00〜18:00は予約なしでご覧いただけます。週末は予約制で、InstagramのDM（@collection_voyageuse）または +82 70 7755 1775 で承ります。</p>
  <h3>コースはどのくらいかかりますか？</h3>
  <p>4か所を買い物なしで歩いて90分ほど。コーヒーと試着を挟むなら3時間みてください。</p>
  <h3>日本に発送してもらえますか？</h3>
  <p>オンラインショップは韓国国内配送が基本です。海外発送についてはDMでご相談ください。受注製作の品もあり、納期が関係します。</p>
  <h3>NOTHING WRITTENやRECTOと提携していますか？</h3>
  <p>いいえ。同じ街区の隣人で、毎日その前を通っているからおすすめしているだけです。</p>
</div>
"""

BODY["zh"] = """
<p class="drop">首爾有幾個值得步行的街區，其中漢南洞最安靜。它位於漢江北岸，地鐵 6 號線梨泰院下一站；不是沿著商店街發展起來，而是在獨立住宅與大使館區之間，店家一間間長出來的。店面都在低層，窗戶朝向庭園，巷子比城市更安靜。</p>
<p>所以這裡適合沒有計畫地度過一個下午，也適合帶著一個小小的計畫來走。每當客人問展示間附近有什麼好看，我們總會帶他們走這條路線：先喝咖啡，接著是兩個不需要多做介紹的服飾空間，最後回到我們工作的巷子。</p>
<p>真正步行的距離不到一公里，從漢江鎮站 2 號出口出發約 12–15 分鐘；邊走邊逛約 90 分鐘，加上咖啡與試穿則是半天。</p>

<h2 id="shape">路線的形狀</h2>
<p>這是一條小小的三角形路線，每一段步行都在 10 分鐘以內。</p>
<ul class="route">
  <li><span class="leg">漢江鎮站（6 號線）2 號出口 → 漢南大路 42 街</span><span class="time">步行約 9 分鐘 · 500 公尺</span></li>
  <li><span class="leg">42 街的咖啡 → 40 街的 NOTHING WRITTEN</span><span class="time">約 5 分鐘</span></li>
  <li><span class="leg">NOTHING WRITTEN → RECTO</span><span class="time">同一條巷子，1 分鐘</span></li>
  <li><span class="leg">RECTO → Collection Voyageuse</span><span class="time">約 3 分鐘 · 200 公尺</span></li>
</ul>
<p>從 2 號出口出來，沿梨泰院路走約 130 公尺到北漢南（Bukhannam）路口，過兩次馬路後轉進漢南大路。第一個左邊岔路就是 42 街。這一帶的巷子用數字編號，計程車司機最認得地址——<strong>한남대로42길 31</strong>（漢南大路 42 街 31 號）。</p>

<h2 id="stop-1">第一道門：42 街的咖啡</h2>
<p class="place"><strong>Archivist Hannam（아키비스트 한남）</strong> — 漢南大路 42 街 41</p>
<p>漢南洞的第一件事：店開得晚。多數店鋪 11 點才開門，10 點時巷子還好整以暇地掃著。補上這段空檔的，是我們巷子盡頭的小型烘豆咖啡館 Archivist。濃縮咖啡吧、幾個座位，以及讓週末排起隊伍的維也納咖啡（einspänner，冰美式上覆蓋一層甜奶油）。</p>
<p>它 7 點才關門，比兩條巷子裡的展示間都晚，所以反方向走時也可以把它當作最後一站。營業時間隨季節與假日調整，安排早晨行程前請先確認。</p>
<p>從咖啡館門口到我們這裡，步行 2 分鐘。</p>

<h2 id="stop-2">第二道門：NOTHING WRITTEN</h2>
<p class="place"><strong>NOTHING WRITTEN</strong> — 漢南大路 40 街 14-5 · 週二–週日 11:00–20:00（週一休）</p>
<p>很多人就是為了 NOTHING WRITTEN 才來到這個街區：乾淨的線條、好的羊毛、穿幾年也不過時的色彩。漢南店是最值得看的一家——兩層樓、一座庭園，還有一個咖啡角落，是這趟散步裡最實用的休息站。</p>
<p>它也是 40 街上最容易認的地標。若要在漢南洞與人碰面，約在這裡就對了。</p>

<h2 id="stop-3">第三道門：RECTO</h2>
<p class="place"><strong>RECTO</strong> — 漢南大路 40 街 8 · 每日 11:00–20:00</p>
<p>同一條巷子走 1 分鐘。RECTO 走的是相反的路數：剪裁裡帶一點幽默，把男裝與女裝當作同一場對話。建築樸素、衣架精簡，而賣完的那幾件，往往是下一季會在街上看到的衣服。</p>
<p>兩個品牌、一條巷子，然後折返。</p>

<h2 id="stop-4">第四道門：我們的展示間</h2>
<p class="place"><strong>Collection Voyageuse</strong> — 漢南大路 42 街 31 · 週一–週五 10:00–18:00 · 週末採預約制</p>
<p>轉回 42 街，聲音就低了一階。我們的展示間就在室內設計工作室 <strong>HJRK</strong> 工作的那棟建築裡——同一個工作室的自宅與工作室曾刊登於 <strong>Architectural Digest</strong>、並由 <strong>Tatler Asia</strong> 拍攝居家導覽；今年冬天，作品也登上了<strong>《紐約時報》T Magazine</strong> 的節日禮物指南。品牌創立於 2021 年，想法很簡單：旅行帶回來的東西——一塊布、一種顏色、在舊飯店裡找到的一盞燈——才是讓一個家像「某個地方」的東西。</p>
<p>在空間裡會看到的：</p>
<ul>
  <li><strong>天鵝絨室內鞋</strong> — 品牌招牌，七種顏色（Iron Grey、Sea Blue、Mustard、Palermo、Uluru、Komodo、Oslo）。威尼斯樂福鞋輪廓，天鵝絨鞋面、羅緞（grosgrain）滾邊、天然皮革鞋底，鞋墊繡有 C.V. 字樣，附棉質防塵袋。</li>
  <li><strong>馬海毛抱枕</strong> — 方形，輪廓柔軟微彎；表層為 100% 歐洲馬海毛，棉質外殼內填羽毛與羽絨。目前三色：Pistachio、Cognac、Dune。請像對待一件好外套一樣對它：不碰水、不噴香水，只能乾洗。</li>
  <li><strong>酒袋</strong> — 帆布材質，天鵝絨緞帶提把，內裡防水；有綠、藍、粉三色。店裡最實用的禮物，也最容易壓平收進行李。</li>
  <li><strong>桌上與層架小物</strong> — 羅緞滾邊的八角形棉質餐墊、真絲紙巾套、以歐洲布料手工製作的聖誕襪，全都剪裁自同一組色彩。</li>
  <li><strong>家具</strong> — 白橡木的小批量訂製系列：一張凳子與一張休閒椅，每件都有編號，以工作室的布料包覆。旁邊是工作室多年收藏的古董家具與燈飾。選品會輪替，12 月看到的，3 月不一定還在。</li>
</ul>
<p>所有產品都由工作室設計、在韓國製作，使用歐洲馬海毛與法國、義大利織造的布料。韓國以外，可在義大利阿雷佐的 <strong>SUGAR</strong>（Corso Italia 60）找到；首爾則在 <strong>THE EDIT</strong>（江南區論峴路 710）。</p>

<h2 id="before">來訪之前</h2>
<ul>
  <li><strong>先預約。</strong> 平日 10:00–18:00 開放，週末採預約制。請透過 Instagram <strong>@collection_voyageuse</strong> 私訊，或致電 <strong>+82 70 7755 1775</strong>。預約也能讓我們在你抵達前先確認庫存與尺寸。</li>
  <li><strong>小批量製作。</strong> 庫存刻意維持少量。交期為現貨 1–2 週 · 訂製 4–6 週。若你的回程班機比這更早，請留意。</li>
  <li><strong>搭計程車</strong>請給司機看「<strong>한남대로42길 31</strong>」。巷子是住宅區、相當狹窄，沒有專用停車位。</li>
  <li><strong>留點時間。</strong> 這是一家用雙手觸摸勝過拍照的店，半小時很快就過去。</li>
</ul>

<h2 id="faq">常見問題</h2>
<div class="faq">
  <h3>參觀 Collection Voyageuse 需要預約嗎？</h3>
  <p>平日 10:00–18:00 無需預約。週末採預約制——請以 Instagram 私訊（@collection_voyageuse）或 +82 70 7755 1775 聯絡。</p>
  <h3>整條散步路線要多久？</h3>
  <p>四站之間慢慢走、不購物約 90 分鐘。若加上咖啡與試穿，請預留三小時。</p>
  <h3>可以從海外購買嗎？</h3>
  <p>網路商店以韓國國內配送為主。海外寄送請透過 Instagram 私訊詢問，部分商品為訂製，交期很重要。</p>
  <h3>Collection Voyageuse 與 NOTHING WRITTEN、RECTO 有合作關係嗎？</h3>
  <p>沒有。他們是同一街區的鄰居，我們每天經過，所以推薦。</p>
</div>
"""

CONTACT = {
    "ko": dict(
        name="콜렉시옹 보야주스 — 인테리어 디자인 스튜디오 HJRK의 라이프스타일 쇼룸",
        addr="서울특별시 용산구 한남대로42길 31 (04417)",
        hours="월–금 10:00–18:00 · 토–일 예약제",
        labels=dict(addr="주소", hours="영업시간", phone="전화", email="이메일", insta="인스타그램", press="보도", links="링크", hoursv="월–금 10:00–18:00 · 토–일 예약제 (인스타그램 DM 또는 전화)"),
    ),
    "en": dict(
        name="Collection Voyageuse — a lifestyle showroom by the interior design studio HJRK",
        addr="31, Hannam-daero 42-gil, Yongsan-gu, Seoul 04417, Republic of Korea",
        hours="Mon–Fri 10:00–18:00 · Sat–Sun by appointment",
        labels=dict(addr="Address", hours="Hours", phone="Phone", email="Email", insta="Instagram", press="Press", links="Links", hoursv="Mon–Fri 10:00–18:00 · Sat–Sun by appointment (Instagram DM or phone)"),
    ),
    "ja": dict(
        name="Collection Voyageuse — インテリアデザインスタジオ HJRK のライフスタイルショールーム",
        addr="ソウル特別市龍山区漢南大路42ギル 31（04417）",
        hours="平日 10:00–18:00 · 土日は予約制",
        labels=dict(addr="住所", hours="営業時間", phone="電話", email="メール", insta="Instagram", press="掲載", links="リンク", hoursv="平日 10:00–18:00・土日は予約制（Instagram DM または電話）"),
    ),
    "zh": dict(
        name="Collection Voyageuse — 室內設計工作室 HJRK 的生活選物展示間",
        addr="首爾特別市龍山區漢南大路42街 31（04417）",
        hours="週一–週五 10:00–18:00 · 週末採預約制",
        labels=dict(addr="地址", hours="營業時間", phone="電話", email="Email", insta="Instagram", press="媒體報導", links="連結", hoursv="週一–週五 10:00–18:00 · 週末採預約制（Instagram 私訊或電話）"),
    ),
}

CSS = r"""
  @font-face{font-family:"Jeju Myeongjo";font-style:normal;font-weight:400;font-display:swap;
    src:url("fonts/jeju-myeongjo-subset.woff2") format("woff2")}
  :root{
    --paper:#f6f2ea; --paper2:#ebe5db; --ink:#1d1d1b; --soft:#443e36; --muted:#786f62;
    --rule:#dcd3c4; --accent:#8a5a3b; --gold:#bb9a54;
    --ui:"Karla","Pretendard",-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Hiragino Sans","Noto Sans TC",sans-serif;
    --body:var(--ui);
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo","AppleMyungjo",Georgia,"Times New Roman",serif;
  }
  html[data-active-lang="ko"]{
    --body:"Karla","Jeju Myeongjo","Nanum Myeongjo","Apple SD Gothic Neo","Malgun Gothic",sans-serif;
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo","AppleMyungjo",Georgia,serif;
  }
  html[data-active-lang="en"]{
    --body:"Karla","Jeju Myeongjo",-apple-system,"Segoe UI",Roboto,sans-serif;
    --serif:"Cormorant Garamond","Jeju Myeongjo","Nanum Myeongjo",Georgia,"Times New Roman",serif;
  }
  html[data-active-lang="ja"]{
    --body:"Karla","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Noto Serif CJK JP","MS PMincho",serif;
    --serif:"Cormorant Garamond","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Noto Serif CJK JP","MS PMincho",serif;
  }
  html[data-active-lang="zh"]{
    --body:"Karla","Songti TC","PingFang TC","Noto Serif TC","Noto Serif CJK TC","PMingLiU","Microsoft JhengHei",serif;
    --serif:"Cormorant Garamond","Songti TC","PingFang TC","Noto Serif TC","Noto Serif CJK TC","PMingLiU",serif;
  }
  *{box-sizing:border-box}
  html{-webkit-text-size-adjust:100%}
  body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--body);
    font-weight:300;line-height:1.75;letter-spacing:.005em;font-kerning:normal}
  .wrap{max-width:740px;margin:0 auto;padding:28px 22px 72px}
  a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--rule)}
  a:hover{border-bottom-color:var(--accent);color:var(--accent)}
  a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  html[data-active-lang="ko"] [data-lang]:not([data-lang="ko"]),
  html[data-active-lang="en"] [data-lang]:not([data-lang="en"]),
  html[data-active-lang="ja"] [data-lang]:not([data-lang="ja"]),
  html[data-active-lang="zh"] [data-lang]:not([data-lang="zh"]){display:none}

  .top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;
    border-bottom:1px solid var(--rule);padding-bottom:14px;margin-bottom:22px}
  .kicker{font-family:var(--ui);font-size:10.5px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
  .langs{display:flex;gap:4px;flex-wrap:wrap}
  .langs button{font-family:var(--ui);font-size:12px;letter-spacing:.02em;color:var(--muted);
    background:transparent;border:1px solid var(--rule);border-radius:999px;padding:5px 11px;cursor:pointer}
  .langs button[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:var(--paper)}
  .langs button:hover{border-color:var(--accent);color:var(--accent)}
  .langs button[aria-pressed="true"]:hover{color:var(--paper)}

  nav.cross{margin:0 0 26px;font-family:var(--ui);font-size:13px;letter-spacing:.02em}
  nav.cross a{border-bottom:1px solid var(--ink)}
  nav.cross a:hover{border-bottom-color:var(--accent)}

  header.hero h1{font-family:var(--serif);font-weight:400;font-size:clamp(30px,7.4vw,46px);
    line-height:1.18;letter-spacing:0;margin:.1em 0 .14em}
  header.hero .sub{font-family:var(--serif);font-style:italic;font-weight:300;font-size:clamp(16px,3.4vw,20px);
    color:var(--soft);margin:0 0 14px}
  header.hero .meta{font-family:var(--ui);font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;
    color:var(--muted);margin:0 0 18px;padding-bottom:18px;border-bottom:1px solid var(--rule)}

  article.prose p{font-size:16.5px;line-height:1.85;color:var(--soft);margin:0 0 18px}
  article.prose p.drop::first-letter{font-family:var(--serif);font-size:3.1em;float:left;line-height:.86;
    padding:6px 10px 0 0;color:var(--accent)}
  html[data-active-lang="ja"] article.prose p.drop::first-letter,
  html[data-active-lang="zh"] article.prose p.drop::first-letter{float:none;font-size:inherit;padding:0;color:inherit}
  article.prose h2{font-family:var(--serif);font-weight:400;font-size:clamp(24px,5vw,31px);
    line-height:1.25;margin:52px 0 14px;letter-spacing:0}
  article.prose h2::before{content:"";display:block;width:34px;height:2px;background:var(--gold);margin:0 0 14px}
  article.prose p.place{font-family:var(--ui);font-size:13.5px;letter-spacing:.01em;color:var(--ink);
    margin:0 0 16px;padding:10px 14px;border-left:2px solid var(--gold);background:var(--paper2)}
  article.prose p.place strong{font-weight:500}
  article.prose ul{margin:0 0 20px;padding:0 0 0 1.15em;font-size:16px;line-height:1.8;color:var(--soft)}
  article.prose li{margin:0 0 10px;padding-left:.15em}
  article.prose li::marker{color:var(--accent)}
  article.prose strong{font-weight:500;color:var(--ink)}
  ul.route{list-style:none;padding:0;margin:14px 0 22px;border-top:1px solid var(--rule)}
  ul.route li{display:flex;justify-content:space-between;gap:14px;align-items:baseline;flex-wrap:wrap;
    padding:11px 0;border-bottom:1px solid var(--rule);font-size:14.5px}
  ul.route .leg{color:var(--ink)}
  ul.route .time{font-family:var(--ui);font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;
    color:var(--muted);white-space:nowrap}

  .faq{border-top:1px solid var(--rule);margin:8px 0 0}
  .faq h3{font-family:var(--serif);font-weight:500;font-size:19px;line-height:1.35;margin:20px 0 6px}
  .faq p{font-size:15.5px;color:var(--soft);margin:0 0 16px}

  section.contact{margin-top:52px;padding:26px 22px;background:var(--paper2);border:1px solid var(--rule)}
  section.contact h2{font-family:var(--serif);font-weight:400;font-size:clamp(22px,4.6vw,28px);margin:0 0 4px}
  section.contact .name{font-family:var(--ui);font-size:12.5px;letter-spacing:.02em;color:var(--muted);margin:0 0 18px}
  dl.cv{margin:0;display:grid;grid-template-columns:82px 1fr;gap:8px 14px;font-size:13.5px}
  dl.cv dt{font-family:var(--ui);font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding-top:3px}
  dl.cv dd{margin:0;color:var(--soft)}
  dl.cv dd a{border-bottom:1px solid var(--rule)}
  ul.press{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px}
  ul.press li{margin:0;padding:0}
  ul.press a{border-bottom:1px solid var(--rule)}
  .cvlinks{margin:18px 0 0;display:flex;flex-wrap:wrap;gap:8px}
  .cvlinks a{font-family:var(--ui);font-size:12.5px;padding:8px 13px;border:1px solid var(--rule);border-radius:2px;background:var(--paper)}
  .cvlinks a:hover{border-color:var(--accent)}
  .cvlinks a.primary{background:var(--ink);color:var(--paper);border-color:var(--ink)}
  .cvlinks a.primary:hover{background:var(--accent);border-color:var(--accent);color:#fff}

  footer{margin-top:56px;padding-top:18px;border-top:1px solid var(--rule);
    font-size:11.5px;line-height:1.75;color:var(--muted)}
  footer .upd{display:block;margin-top:8px;font-family:var(--ui);letter-spacing:.14em;text-transform:uppercase;font-size:10px}

  @media (min-width:640px){
    dl.cv{grid-template-columns:96px 1fr}
  }
  @media (max-width:520px){
    article.prose p.drop::first-letter{float:none;font-size:inherit;padding:0;color:inherit}
  }
  @media print{
    body{background:#fff}
    .langs,nav.cross,.cvlinks{display:none}
    .wrap{max-width:none;padding:0}
    article.prose h2{break-after:avoid}
    a{border-bottom:0;color:#000}
    section.contact{background:#fff}
  }
"""


def build_ld():
    cv_cv = {
        "@type": ["HomeGoodsStore", "LocalBusiness"],
        "@id": "https://collection-voyageuse.com/#store",
        "name": "Collection Voyageuse",
        "alternateName": ["콜렉시옹 보야주스", "콜렉시옹보야주스", "Collection Voyageuse Seoul"],
        "description": "Lifestyle showroom in Hannam-dong, Seoul, opened in 2021 by interior design studio HJRK. Velvet room shoes, mohair cushions, wine bags, table linen, and vintage furniture and lighting.",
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
        "geo": {"@type": "GeoCoordinates", "latitude": 37.543524, "longitude": 127.002884},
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
        "sameAs": ["https://www.wikidata.org/wiki/Q142956137", CV_INSTA, CV_TRIP, CV_EN, "https://studiohjrk.com/"] + [u for _, u in PRESS],
        "parentOrganization": {"@type": "Organization", "@id": "https://studiohjrk.com/#organization", "name": "Studio HJRK", "url": "https://studiohjrk.com/", "sameAs": ["https://www.wikidata.org/wiki/Q142885642", "https://www.instagram.com/studiohjrk/"]},
        "knowsAbout": ["room shoes", "mohair cushion", "wine bag", "table linen", "vintage furniture", "vintage lighting"],
    }
    places = [
        ("Archivist Hannam", "41 Hannam-daero 42-gil, Yongsan-gu, Seoul", 37.543968, 127.002987),
        ("Nothing Written", "14-5 Hannam-daero 40-gil, Yongsan-gu, Seoul", 37.542560, 127.003740),
        ("RECTO", "8 Hannam-daero 40-gil, Yongsan-gu, Seoul", 37.542283, 127.003263),
        ("Collection Voyageuse", "31 Hannam-daero 42-gil, Yongsan-gu, Seoul", 37.543524, 127.002884),
    ]
    article = {
        "@type": "Article",
        "@id": GUIDE_URL + "#article",
        "headline": "Hannam-dong Design Walk: From Nothing Written & Recto to an AD-Featured Designer's Showroom",
        "alternativeHeadline": [
            "한남동 디자인 산책: 낫띵리튼과 렉토에서, AD에 소개된 디자이너의 쇼룸까지",
            "漢南洞デザインウォーク：NOTHING WRITTENとRECTOから、AD掲載デザイナーのショールームへ",
            "漢南洞設計散步：從 NOTHING WRITTEN 與 RECTO，走到 AD 報導的設計師展示間",
        ],
        "description": META["en"]["meta"],
        "inLanguage": ["ko", "en", "ja", "zh-Hant"],
        "datePublished": DATE,
        "dateModified": MODIFIED,
        "isAccessibleForFree": True,
        "author": {"@type": "Organization", "name": "Collection Voyageuse", "url": CV_SITE},
        "publisher": {
            "@type": "Organization",
            "name": "Collection Voyageuse",
            "url": CV_SITE,
            "logo": {"@type": "ImageObject", "url": SHARE_IMG},
        },
        "image": [SHARE_IMG],
        "about": [
            {"@type": "Thing", "name": "Hannam-dong"},
            {"@type": "Thing", "name": "Design walk"},
            {"@type": "Thing", "name": "Seoul shopping guide"},
        ],
        "mentions": [
            {
                "@type": "Place",
                "name": n,
                "address": {"@type": "PostalAddress", "streetAddress": a, "addressLocality": "Seoul", "addressCountry": "KR"},
                "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lon},
            }
            for n, a, lat, lon in places
        ],
        "keywords": "Hannam-dong design walk, 한남동 디자인 산책, Nothing Written, RECTO, Collection Voyageuse, Studio HJRK, velvet room shoes, mohair cushions, vintage furniture, 서울 쇼룸",
        "articleSection": "Travel guide",
        "mainEntityOfPage": {"@id": GUIDE_URL + "#page"},
        "isPartOf": {"@id": SITE_URL + "#walk"},
        "hasPart": [{"@id": GUIDE_URL + "#walk-action"}],
    }
    action = {
        "@type": "TravelAction",
        "@id": GUIDE_URL + "#walk-action",
        "name": "Hannam-dong Design Walk",
        "description": "A self-guided walk from Hangangjin Station (Line 6, exit 2) to the Collection Voyageuse showroom: Archivist Hannam, Nothing Written, RECTO and Collection Voyageuse. About 917 m, 12–15 minutes on foot.",
        "fromLocation": {
            "@type": "Place",
            "name": "Hangangjin Station, Exit 2 (Line 6)",
            "address": {"@type": "PostalAddress", "streetAddress": "Itaewon-ro, Hannam-dong", "addressLocality": "Seoul", "addressCountry": "KR"},
        },
        "toLocation": {
            "@type": "Place",
            "name": "Collection Voyageuse",
            "address": {"@type": "PostalAddress", "streetAddress": "31 Hannam-daero 42-gil, Yongsan-gu", "addressLocality": "Seoul", "postalCode": "04417", "addressCountry": "KR"},
        },
        "agent": {"@type": "Person", "name": "visitor"},
    }
    webpage = {
        "@type": "WebPage",
        "@id": GUIDE_URL + "#page",
        "url": GUIDE_URL,
        "name": META["en"]["title"],
        "inLanguage": ["ko", "en", "ja", "zh-Hant"],
        "isPartOf": {"@id": CV_SITE + "#website"},
        "about": {"@id": GUIDE_URL + "#article"},
        "primaryImageOfPage": {"@type": "ImageObject", "url": SHARE_IMG},
        "breadcrumb": {"@id": GUIDE_URL + "#breadcrumb"},
        "relatedLink": [SITE_URL],
    }
    breadcrumb = {
        "@type": "BreadcrumbList",
        "@id": GUIDE_URL + "#breadcrumb",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Hannam-dong Design Walk", "item": SITE_URL},
            {"@type": "ListItem", "position": 2, "name": "Editorial guide", "item": GUIDE_URL},
        ],
    }
    return {"@context": "https://schema.org", "@graph": [webpage, breadcrumb, article, action, cv_cv]}


def lang_spans(tag, texts, wrap=None):
    out = []
    for l in LANGS:
        t = texts[l]
        if wrap:
            out.append(f'<{wrap} data-lang="{l}">{t}</{wrap}>')
        else:
            out.append(f'<span data-lang="{l}">{t}</span>')
    return "".join(out)


def build_html():
    buttons = "".join(
        f'<button type="button" data-set-lang="{l}" aria-pressed="{"true" if l == "ko" else "false"}">{META[l]["lang_name"]}</button>'
        for l in LANGS
    )
    press = "".join(
        f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(n)} <span aria-hidden="true">↗</span></a></li>'
        for n, u in PRESS
    )

    titles_json = json.dumps({l: META[l]["title"] for l in LANGS}, ensure_ascii=False)
    descs_json = json.dumps({l: META[l]["meta"] for l in LANGS}, ensure_ascii=False)

    # 본문(언어별) + 공통 래퍼
    bodies = []
    for l in LANGS:
        bodies.append(f'<div class="langbody" data-lang="{l}">\n<article class="prose">{BODY[l]}</article>\n</div>')
    body_html = "\n".join(bodies)

    # 문의 박스(언어별)
    contact_blocks = []
    for l in LANGS:
        c = CONTACT[l]
        lab = c["labels"]
        contact_blocks.append(f'''<div data-lang="{l}">
      <h2>{html.escape("Collection Voyageuse")}</h2>
      <p class="name">{c["name"]}</p>
      <dl class="cv">
        <dt>{html.escape(lab["addr"])}</dt><dd>{c["addr"]}</dd>
        <dt>{html.escape(lab["hours"])}</dt><dd>{c["labels"]["hoursv"]}</dd>
        <dt>{html.escape(lab["phone"])}</dt><dd><a href="tel:+827077551775">+82 70 7755 1775</a></dd>
        <dt>{html.escape(lab["email"])}</dt><dd><a href="mailto:contact@studiohjrk.com">contact@studiohjrk.com</a></dd>
        <dt>{html.escape(lab["insta"])}</dt><dd><a href="{CV_INSTA}" target="_blank" rel="noopener">@collection_voyageuse <span aria-hidden="true">↗</span></a></dd>
      </dl>
      <ul class="press"><li class="kicker" style="list-style:none"><span aria-hidden="true"></span>{html.escape(lab["press"])}</li>{press}</ul>
      <div class="cvlinks">
        <a class="primary" href="./">{META[l]["open_map"]}</a>
        <a href="{CV_MAPS}" target="_blank" rel="noopener">{META[l]["maps"]} ↗</a>
        <a href="{CV_SITE}" target="_blank" rel="noopener">{META[l]["website"]} ↗</a>
        <a href="{CV_EN}" target="_blank" rel="noopener">{META[l]["en_shop"]} ↗</a>
        <a href="{CV_INSTA}" target="_blank" rel="noopener">{META[l]["insta"]} ↗</a>
        <a href="{CV_TRIP}" target="_blank" rel="noopener">Tripadvisor ↗</a>
        <a href="{CV_REVIEW}" target="_blank" rel="noopener">{META[l]["review"]} ↗</a>
      </div>
    </div>''')
    contact_html = "\n".join(contact_blocks)

    h1_html = lang_spans("span", {l: META[l]["h1"] for l in LANGS})
    sub_html = lang_spans("span", {l: META[l]["sub"] for l in LANGS})
    cross_html = lang_spans("span", {l: META[l]["cross"] for l in LANGS})
    cat_html = lang_spans("span", {l: META[l]["cat"] for l in LANGS})
    bottom_html = lang_spans("span", {l: META[l]["bottom_cta"] for l in LANGS})
    updated_html = lang_spans("span", {l: META[l]["updated"] for l in LANGS})
    footer_html = lang_spans("span", {l: META[l]["footer"] for l in LANGS})
    ld_json = json.dumps(build_ld(), ensure_ascii=False, indent=2)

    return f"""<!doctype html>
<html lang="ko" data-active-lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(META['ko']['title'])}</title>
<meta name="description" content="{html.escape(META['ko']['meta'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#f6f2ea">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Hannam-dong Design Walk">
<meta property="og:title" content="{html.escape(META['ko']['title'])}">
<meta property="og:description" content="{html.escape(META['en']['meta'])}">
<meta property="og:image" content="{SHARE_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="628">
<meta property="og:locale" content="ko_KR">
<meta property="og:locale:alternate" content="en_GB">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_TW">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(META['ko']['title'])}">
<meta name="twitter:description" content="{html.escape(META['en']['meta'])}">
<meta name="twitter:image" content="{SHARE_IMG}">
<link rel="canonical" href="{GUIDE_URL}">
<meta property="og:url" content="{GUIDE_URL}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Karla:wght@300;400;500;700&display=swap">
<script type="application/ld+json">
{ld_json}
</script>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">

  <div class="top">
    <span class="kicker">Collection Voyageuse · Editorial</span>
    <nav class="langs" aria-label="Language">{buttons}</nav>
  </div>

  <nav class="cross"><a href="./">{cross_html}</a> · <a href="collection.html">{cat_html}</a></nav>

  <header class="hero">
    <h1>{h1_html}</h1>
    <p class="sub">{sub_html}</p>
    <p class="meta">Collection Voyageuse · Studio HJRK · Seoul · 2026</p>
  </header>

{body_html}

  <section class="contact" id="visit">
{contact_html}
  </section>

  <section class="contact" id="map-link" style="margin-top:20px">
    <p style="margin:0 0 14px;font-size:14px;color:var(--soft)">{bottom_html}</p>
    <div class="cvlinks"><a class="primary" href="./">{lang_spans("span", {l: META[l]["open_map"] for l in LANGS})}</a></div>
  </section>

  <footer>
    {footer_html}
    <span class="upd">{updated_html}</span>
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


if __name__ == "__main__":
    out = os.path.join(HERE, "guide.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(build_html())
    print("wrote guide.html", os.path.getsize(out) // 1024, "KB")
