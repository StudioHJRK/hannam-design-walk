# Hannam-dong Design Walk · 한남동 디자인 산책

A one-kilometre, six-stop design walk in Hannam-dong, Seoul — built as a single static HTML file so it can live on GitHub Pages, be sent as one link, or be printed for a concierge desk.

한강진역 2번 출구에서 시작해 42길과 40길을 잇는 약 1km, 여섯 곳의 산책 코스입니다. 파일 하나로 끝나는 정적 페이지라 GitHub Pages에 그대로 올리거나, 링크 하나로 보내거나, 호텔 컨시어지 데스크에 인쇄해 둘 수 있습니다.

---

## 1. What is in this folder

| File | What it is |
|---|---|
| `index.html` | The whole site. No external CSS, JS or map tiles. Typography follows studiohjrk.com — Karla (Latin sans) + Jeju Myeongjo (Korean serif) and Cormorant Garamond standing in for Ogg Roman on display headings — loaded from Google Fonts, with the Korean serif self-hosted as a ~57 KB subset. All four languages have system-font fallbacks and render cleanly offline. 4 languages (한국어 · English · 日本語 · 繁體中文) with a top-right toggle. `Article` + `ItemList` + `LocalBusiness` + `WebPage` JSON-LD in `<head>` with absolute `@id`s. |
| `fonts/jeju-myeongjo-subset.woff2` | Subset of Jeju Myeongjo (제주명조, free licence) containing every glyph the page uses. `build_map.py` regenerates it from `fonts/JejuMyeongjo.woff` (full font, kept locally, not committed) whenever the copy changes. |
| `hannam-design-walk.geojson` | The same course as open map data: 1 start point, 6 stop points, 1 schematic connector line. Drop it into geojson.io, QGIS, Mapbox or a Leaflet page. |
| `build_map.py` | The generator. All copy, hours and coordinates live in one Python file; edit and re-run to regenerate both files. |

Preview locally:

```bash
cd cv-marketing/hannam-design-walk
python3 -m http.server 8000
# open http://localhost:8000/
```

Rebuild after editing hours or copy:

```bash
python3 build_map.py
```

## 2. The course

| # | Stop | Address | Hours (checked 2026-12-16) |
|---|---|---|---|
| — | Hangangjin Stn, exit 2 (Line 6) | 이태원로, 한남동 | — |
| 01 | Archivist Hannam · 아키비스트 한남 (café · roastery) | 한남대로42길 41, 1F | 09:00–19:00 (weekends from 10:00; varies) |
| 02 | Nothing Written · 낫띵리튼 (clothing + café corner) | 한남대로40길 14-5 | Tue–Sun 11:00–20:00, closed Mon |
| 03 | RECTO · 렉토 (clothing, courtyard building) | 한남대로40길 8 | Daily 11:00–20:00 |
| 04 | SCHO · 쇼 (jewellery atelier + café The Room) | 한남대로42가길 4, 1F | Mon–Sat 14:00–19:00, closed Sun |
| 05 | Forget Me Not Sweets · 포겟미낫 스위츠 (dessert café) | 한남대로40길 22, B1 | Daily 10:00–22:00 (LO 21:30) |
| 06 | **Collection Voyageuse** · 콜렉시옹 보야주스 (living showroom) | 한남대로42길 31 | Mon–Fri 10:00–18:00 · weekends by appointment |

The "whole course" button uses Google Maps waypoints by name (`Archivist Hannam|Nothing Written|RECTO|SCHO|Forget Me Not Sweets`). Google sometimes resolves a name to the wrong branch — if the drawn route looks off, replace the waypoints with the street addresses from the table above.

Walking distance measured on the OSM foot network (OSRM, 2026-12-16): **917 m, about 12 minutes**; allow 20–45 minutes with the shops. Kakao Map measures the same sequence at about 1.1 km / 20 minutes, because it routes the crossings differently. Tuesday to Saturday is the best day: SCHO closes Sunday, Nothing Written closes Monday, and SCHO only opens at 14:00.

## 3. Before you publish

1. **URLs — already set.** The site is live at `https://studiohjrk.github.io/hannam-design-walk/`. `<link rel="canonical">`, `og:url` and the JSON-LD `@id`s (`#walk`, `#walk-course`, `#walk-page`) all point at that absolute URL. If a custom domain is added later, change `SITE_URL` at the top of `build_map.py` and rebuild.
2. **Check the share image.** `og:image` points at the Collection Voyageuse share image already used on the shop site (`/web/upload/share-image-1-…jpg`, verified HTTP 200 on 2026-12-16). If you would rather use the 1200×628 crop in `cv-marketing/og-cover-cv-1200x628.jpg`, upload it and change the one line.
3. **Refresh the hours.** Hours change with the season. Every string is in `build_map.py` under `STOPS` — edit, run `python3 build_map.py`, commit.

### Deploying on GitHub Pages

```bash
cd cv-marketing/hannam-design-walk   # this folder becomes the repository
git init
git add . && git commit -m "Hannam-dong design walk map"
git branch -M main
git remote add origin git@github.com:<account>/hannam-design-walk.git
git push -u origin main
```

Then in the repository: **Settings → Pages → Source: Deploy from a branch → main / (root)**. This is already done — the page is live at `https://studiohjrk.github.io/hannam-design-walk/`. A custom domain (for example `walk.collection-voyageuse.com`) can be added in the same screen, with a `CNAME` file in the repository root.

If you would rather not maintain two copies, keep this folder as the source of truth and publish from it with a small GitHub Action, or simply upload `index.html` to the Café24 FTP under a `/walk/` directory — it has no build step.

## 4. Using it at the showroom and with hotels

- **Print.** `Ctrl/Cmd + P` gives a clean A4 sheet: the language toggle and the big button are hidden in print CSS. For an A5 card, print at 70%.
- **QR.** Point any QR generator at the live URL and put it on the existing A5 stand (`CV_Google_Review_QR_Stand.pdf` is the review stand; this is a separate one). One QR, four languages — the page picks the visitor's browser language on first load and remembers a manual choice in `localStorage`.
- **Concierge mail.** The link replaces the multi-page PDF you would otherwise attach: one URL, Korean and English in the same file, with Google Maps one-tap links per stop.
- **Instagram.** Use it as the "course" link in bio instead of a saved Google Maps list; Maps lists cannot carry hours, phone numbers or the press links.

## 5. Data, attribution and the line not to cross

- **Coordinates**: Collection Voyageuse `37.543524, 127.002884` (Google Maps listing — approximate; confirm once with the Google Business Profile pin). The other five stops come from Korean public commercial data (소상공인 상가정보) and map listings. Station point from OpenStreetMap.
- **Route measurement**: OSRM foot profile on OpenStreetMap data. The GeoJSON connector line is **schematic**, not a turn-by-turn route — the property `role: schematic_connector` says so. OSM's foot network in these lanes is incomplete, so do not present that line as walking directions.
- **Licence**: the page text and the compiled GeoJSON are Collection Voyageuse's. OSM-derived parts are © OpenStreetMap contributors, ODbL 1.0 — the credit line is already in the page footer and in the GeoJSON `attribution` field. Keep it.
- **Other brands**: Nothing Written, RECTO, SCHO, Archivist and Forget Me Not Sweets are named only to describe where they are on the route. The footer says in four languages that this is not a partnership. Do not add "collaboration", "partner" or "official" to those names, and do not put another brand's name into a shop's own map listing (Google, Naver and Foursquare all treat that as spam).
- **Facts to keep straight**: Forget Me Not Sweets is a dessert café, not a jewellery or living shop. Archivist is a coffee roastery. Collection Voyageuse is the only stop that requires a booking.

## 6. Reddit draft — r/koreatravel

Posting this is your call: it is public, it carries your account name, and the subreddit's self-promotion rules apply. Read the current rules and the wiki before posting; if a weekly thread or a "no self-promo" rule exists, put it there instead. Disclose the connection in the first paragraph — the draft below does, and that is the part not to remove.

> **Title:** A 1 km design walk in Hannam-dong that isn't Seongsu (6 stops, all free to enter)
>
> Hannam-dong gets skipped by most first-time visitors because the interesting part isn't on a main road — it's a residential lane behind the fashion flagships. I mapped a short loop that starts at Hangangjin Station (Line 6, exit 2) and takes about an hour if you actually go into the shops.
>
> **Disclosure:** the last stop is a showroom run by my family's design studio, so treat this as a curated route rather than a neutral list. The other five are just places I walk to.
>
> 1. **Archivist Hannam** — coffee roastery at the top of 42-gil. Opens 9am; good first stop because everything else opens later.
> 2. **Nothing Written** — clothing, but the building is a house with a café corner downstairs. Closed Mondays.
> 3. **RECTO** — two floors around a courtyard. Worth it even if you don't buy.
> 4. **SCHO** — small jewellery atelier with a café (The Room) behind the shop. Opens at 2pm, closed Sundays.
> 5. **Forget Me Not Sweets** — Japanese-style pudding and cake, basement of 40-gil. Open till 10pm.
> 6. **Collection Voyageuse** — living showroom: velvet room shoes, mohair cushions, carpets, vintage furniture. Weekdays 10–18; weekends need a booking (Instagram DM).
>
> Practical notes: total walking is under 1 km. Tue–Sat works best (SCHO closed Sun, Nothing Written closed Mon). No parking anywhere in these lanes — taxi drivers know "한남대로42길 31". Hours as of December 2026, so check each shop's Instagram before you go.
>
> Full map with hours, phones and Google Maps links in four languages: [link]
>
> Happy to answer questions about the neighbourhood.
>
> *Things that would make this post better before publishing:* add 2–3 of your own photos (Reddit responds to photos far more than to links), and mention one place **near** the route that you have nothing to do with — it reads as a real recommendation, not an advert.

---

## 7. 한국어 — 이 폴더를 쓰는 방법

**무엇인가** — 한남동 42길·40길을 걷는 약 1km, 여섯 곳의 코스입니다. `index.html` 한 파일(+ `fonts/jeju-myeongjo-subset.woff2`)로 사이트가 완성되고, `hannam-design-walk.geojson`은 같은 코스를 지도 데이터로 담았습니다. 외부 스크립트·지도 타일은 쓰지 않습니다. 타이포그래피는 studiohjrk.com과 같은 계열 — Karla(라틴 본문) · Jeju Myeongjo(한글 명조, 자체 호스팅 서브셋) · 제목은 Cormorant Garamond(Ogg Roman 대체) — 이고, 구글 폰트가 막히는 환경에서도 시스템 폰트로 그대로 읽힙니다.

**언어** — 오른쪽 위 `한국어 / English / 日本語 / 繁體中文`. 방문자의 브라우저 언어로 처음 열리고, 직접 고른 언어는 그 브라우저에 기억됩니다. 인쇄할 때는 언어 버튼과 큰 버튼이 자동으로 빠집니다.

**고칠 때** — 영업시간·문구·좌표는 전부 `build_map.py` 안의 `STOPS`에 있습니다. 고친 뒤 `python3 build_map.py`를 실행하면 `index.html`과 `.geojson`이 함께 새로 만들어집니다. 손으로 `index.html`을 고치면 다음 생성 때 덮어써지니, 반드시 생성기 쪽을 고치세요.

**올릴 때** — GitHub Pages(`StudioHJRK/hannam-design-walk`, `main / root`)에 이미 게시돼 있습니다: https://studiohjrk.github.io/hannam-design-walk/ . `canonical`·`og:url`·JSON-LD `@id`는 모두 이 주소의 절대 URL로 박혀 있습니다(`build_map.py`의 `SITE_URL`). 카페24 FTP의 `/walk/` 폴더에 `index.html`과 `fonts/jeju-myeongjo-subset.woff2`를 같은 구조로 올려도 동작합니다(빌드 과정 없음).

**현장에서** — 인쇄해서 A5로 줄이면 컨시어지 데스크용 카드가 됩니다. QR 하나로 네 개 언어가 열리므로, 호텔·게스트하우스에는 PDF 대신 링크 한 줄을 보내면 됩니다.

**주의할 선** — 이 코스에 함께 소개된 낫띵리튼·렉토·scho·아키비스트·포겟미낫은 위치를 설명하기 위해 이름만 적은 곳입니다. 제휴·협업으로 읽히는 표현을 넣지 마세요. 페이지 하단에 네 개 언어로 그 사실을 밝혀 두었습니다.

**확인된 사실과 아닌 것** — 좌표 중 콜렉시옹 보야주스는 구글 지도 값(37.543524, 127.002884)으로, 비즈니스 프로필 핀으로 한 번 더 확인하는 편이 좋습니다. 도보 917m는 OpenStreetMap 보행망 기준 측정값이고, GeoJSON의 연결선은 방향을 보여 주기 위한 도식입니다(경로 안내가 아님). 영업시간은 2026년 12월 16일 확인 기준입니다.
