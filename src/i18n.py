#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""17 语种界面词典。只翻 UI 与枚举值；模型名/数字/日期不翻译。"""

LANGS = [
    # (slug, 本语言自称, hreflang, dir)
    ("en",    "English",            "en",      "ltr"),
    ("zh-cn", "简体中文",            "zh-CN",   "ltr"),
    ("zh-tw", "繁體中文",            "zh-TW",   "ltr"),
    ("ja",    "日本語",              "ja",      "ltr"),
    ("ko",    "한국어",              "ko",      "ltr"),
    ("es",    "Español",            "es",      "ltr"),
    ("fr",    "Français",           "fr",      "ltr"),
    ("de",    "Deutsch",            "de",      "ltr"),
    ("pt",    "Português",          "pt",      "ltr"),
    ("ru",    "Русский",            "ru",      "ltr"),
    ("ar",    "العربية",             "ar",      "rtl"),
    ("he",    "עברית",               "he",      "rtl"),
    ("hi",    "हिन्दी",               "hi",      "ltr"),
    ("th",    "ไทย",                 "th",      "ltr"),
    ("vi",    "Tiếng Việt",         "vi",      "ltr"),
    ("id",    "Bahasa Indonesia",   "id",      "ltr"),
    ("tl",    "Filipino",           "tl",      "ltr"),
]

T = {}

T["en"] = {
 "site_name":"Free LLM Radar","site_tagline":"Free LLM APIs and free AI tokens, checked every day",
 "site_desc":"Free LLM APIs and free AI tokens, checked daily: keyless gateways, signup credits, free tiers, each with its last-verified date and how long it has stayed live.",
 "nav_home":"Home","nav_models":"All entries","nav_daily":"Daily archive","nav_dead":"Dead ends","nav_method":"Method",
 "h_home":"Free LLM APIs, still live today","h_models":"All free LLM APIs","h_daily":"Free LLM API changes, day by day","h_dead":"Free LLM APIs that stopped working","h_method":"How we verify",
 "lbl_total":"Entries","lbl_instock":"Live","lbl_days":"Days archived","lbl_first_found":"First seen","lbl_last_verified":"Last checked",
 "lbl_in_stock_days":"Days live","lbl_provider":"Name","lbl_type":"Type","lbl_region":"Region","lbl_endpoint":"Upstream endpoint",
 "lbl_quota":"Quota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Concurrent",
 "lbl_key":"API key","lbl_card":"Credit card","lbl_phone":"Phone","lbl_training":"Used for training","lbl_tos":"ToS risk",
 "lbl_cred":"Confidence","lbl_chain":"Supply chain","lbl_notes":"Notes","lbl_status":"Status","lbl_sources":"Sources",
 "st_active":"Live","st_retired":"Retired","st_flapping":"Flapping",
 "fm_permanent":"Permanently free","fm_rate_limited":"Free with rate limits","fm_onetime":"One-time credit","fm_limited_time":"Time-limited",
 "ty_register":"Signup free tier","ty_keyless":"Keyless gateway","ty_promo":"Promotion","ty_aggregator":"Aggregator",
 "yes":"Yes","no":"No","unknown":"Not disclosed",
 "tos_low":"Low","tos_mid":"Medium","tos_high":"High",
 "sec_picks":"Best to claim today","sec_gateway":"Gateway health","sec_structure":"Structure","sec_ideas":"Ideas","sec_alerts":"Alerts and retirements",
 "daily_index_title":"Free LLM API changes, logged day by day: new gateways, new limits, deaths and recoveries, with the HTTP status we saw.","daily_day_n":"Day {n}","daily_entries":"Entries that day",
 "view_detail":"Details","back":"Back","prev":"Previous","next":"Next","date_label":"Date","source_label":"Source",
 "license_note":"Code: MIT licence. Snapshots: CC BY 4.0. Full history by licence.","disclaimer":"Facts and risks only. Confirm with the provider before relying on a quota.",
 "translated_note":"This page is machine-assisted localisation. The English version is the reference.","english_only":"Full text available in English only.",
 "dead_title":"What we tried and what failed", "dead_desc":"Free LLM APIs that stopped working: 16 confirmed dead and 2 wrongly buried, each with the probe that proved it and why it died.",
 "dead_intro":"Negative results are the hardest thing to copy. Each line cost a probe.",
 "method_title":"Method","updated":"Updated",
 "search":"Search","all":"All","lang_switch":"Language","no_js":"This page works without JavaScript.","table_hint":"Quota figures are published values, not measured throughput.",
 "zh_source_note":"Daily entries below were written in Chinese, the project's working language. Headings and figures are localised; the prose is the original record.",
 "since_note":"Days live counts from our first record of the entry (2026-11-01 at the earliest), not the provider's launch.",
}
T["zh-cn"] = {
 "site_name":"免费模型雷达","site_tagline":"每日核验的免费大模型 API 与 AI Token",
 "site_desc":"每日核验的免费大模型 API 与 AI Token 清单：免密网关、注册赠送、免费额度，每条都写明最后一次核验日期与已在线天数。",
 "nav_home":"首页","nav_models":"全部条目","nav_daily":"每日存档","nav_dead":"死路记录","nav_method":"核查方法",
 "h_home":"免费大模型 API，今天还在线的","h_models":"全部免费大模型 API","h_daily":"免费大模型 API 的逐日变动","h_dead":"已经失效的免费大模型 API","h_method":"我们怎么核验",
 "lbl_total":"条目","lbl_instock":"在架","lbl_days":"已存档天数","lbl_first_found":"首次发现","lbl_last_verified":"最后核验",
 "lbl_in_stock_days":"在架天数","lbl_provider":"名称","lbl_type":"类型","lbl_region":"地区","lbl_endpoint":"上游端点",
 "lbl_quota":"额度","lbl_rpm":"每分钟请求","lbl_rpd":"每日请求","lbl_tpm":"每分钟 Token","lbl_concurrent":"并发",
 "lbl_key":"需要 Key","lbl_card":"需要信用卡","lbl_phone":"需要手机号","lbl_training":"数据用于训练","lbl_tos":"ToS 风险",
 "lbl_cred":"可信度","lbl_chain":"供应链","lbl_notes":"说明","lbl_status":"状态","lbl_sources":"来源",
 "st_active":"有效","st_retired":"失效","st_flapping":"波动",
 "fm_permanent":"永久免费","fm_rate_limited":"免费但限速","fm_onetime":"一次性赠送","fm_limited_time":"限时免费",
 "ty_register":"注册免费层","ty_keyless":"免密网关","ty_promo":"福利活动","ty_aggregator":"聚合项目",
 "yes":"是","no":"否","unknown":"未公开",
 "tos_low":"低","tos_mid":"中","tos_high":"高",
 "sec_picks":"今日最值得领","sec_gateway":"网关健康","sec_structure":"结构分布","sec_ideas":"今日灵感","sec_alerts":"判据与到期",
 "daily_index_title":"免费大模型 API 的逐日变动：新上线、额度调整、失效与复活，每次附上当时的 HTTP 状态。","daily_day_n":"第 {n} 天","daily_entries":"当日条目",
 "view_detail":"查看详情","back":"返回","prev":"上一天","next":"下一天","date_label":"日期","source_label":"来源",
 "license_note":"代码 MIT · 近期快照 CC BY 4.0 · 历史全量与 API 需授权。","disclaimer":"只陈述事实与风险。依赖任何额度前请以提供方页面为准。免费层随时可能变更。",
 "translated_note":"本页为本地化版本，英文版为参照。","english_only":"完整正文仅英文版提供。",
 "dead_title":"我们试过、并且失败了的", "dead_desc":"已经失效的免费大模型 API：16 条确认失效、2 条误判复活，每条附上判定所依据的探测结果与失效原因。",
 "dead_intro":"负向结果最难被抄。每一条都花掉一次探测。",
 "method_title":"核查方法","updated":"更新于",
 "search":"搜索","all":"全部","lang_switch":"语言","no_js":"本页无需 JavaScript 亦可阅读。","table_hint":"额度为公开宣称值，不等同于实测吞吐。",
 "zh_source_note":"下方日报条目原文为中文（本项目工作语言）。标题与数字已本地化，正文保留原始记录。",
 "since_note":"「在架天数」自本项目首次记录该条目起算（最早 2026-11-01），不等于提供方的上线日期。",
}
T["zh-tw"] = {
 "site_name":"免費模型雷達","site_tagline":"每日核驗的免費大模型 API 與 AI Token",
 "site_desc":"每日核驗的免費大模型 API 與 AI Token 清單：免密網關、註冊贈送、免費額度，每條都寫明最後一次核驗日期與已上線天數。",
 "nav_home":"首頁","nav_models":"全部條目","nav_daily":"每日存檔","nav_dead":"死路記錄","nav_method":"查核方法",
 "h_home":"免費大模型 API，今天還在線的","h_models":"全部免費大模型 API","h_daily":"免費大模型 API 的逐日變動","h_dead":"已經失效的免費大模型 API","h_method":"我們怎麼查核",
 "lbl_total":"條目","lbl_instock":"在架","lbl_days":"已存檔天數","lbl_first_found":"首次發現","lbl_last_verified":"最後查核",
 "lbl_in_stock_days":"在架天數","lbl_provider":"名稱","lbl_type":"類型","lbl_region":"地區","lbl_endpoint":"上游端點",
 "lbl_quota":"額度","lbl_rpm":"每分鐘請求","lbl_rpd":"每日請求","lbl_tpm":"每分鐘 Token","lbl_concurrent":"併發",
 "lbl_key":"需要 Key","lbl_card":"需要信用卡","lbl_phone":"需要手機號","lbl_training":"資料用於訓練","lbl_tos":"ToS 風險",
 "lbl_cred":"可信度","lbl_chain":"供應鏈","lbl_notes":"說明","lbl_status":"狀態","lbl_sources":"來源",
 "st_active":"有效","st_retired":"失效","st_flapping":"波動",
 "fm_permanent":"永久免費","fm_rate_limited":"免費但限速","fm_onetime":"一次性贈送","fm_limited_time":"限時免費",
 "ty_register":"註冊免費層","ty_keyless":"免密閘道","ty_promo":"福利活動","ty_aggregator":"聚合專案",
 "yes":"是","no":"否","unknown":"未公開",
 "tos_low":"低","tos_mid":"中","tos_high":"高",
 "sec_picks":"今日最值得領","sec_gateway":"閘道健康","sec_structure":"結構分布","sec_ideas":"今日靈感","sec_alerts":"判據與到期",
 "daily_index_title":"免費大模型 API 的逐日變動：新上線、額度調整、失效與復活，每次附上當時的 HTTP 狀態。","daily_day_n":"第 {n} 天","daily_entries":"當日條目",
 "view_detail":"查看詳情","back":"返回","prev":"前一天","next":"後一天","date_label":"日期","source_label":"來源",
 "license_note":"程式碼 MIT · 近期快照 CC BY 4.0 · 歷史全量與 API 需授權。","disclaimer":"只陳述事實與風險。依賴任何額度前請以提供方頁面為準。免費層隨時可能變更。",
 "translated_note":"本頁為本地化版本，英文版為參照。","english_only":"完整正文僅英文版提供。",
 "dead_title":"我們試過、並且失敗了的", "dead_desc":"已經失效的免費大模型 API：16 條確認失效、2 條誤判復活，每條附上判定所依據的探測結果與失效原因。",
 "dead_intro":"負向結果最難被抄。每一條都花掉一次探測。",
 "method_title":"查核方法","updated":"更新於",
 "search":"搜尋","all":"全部","lang_switch":"語言","no_js":"本頁無需 JavaScript 亦可閱讀。","table_hint":"額度為公開宣稱值，不等同於實測吞吐。",
 "zh_source_note":"下方日報條目原文為中文（本專案工作語言）。標題與數字已本地化，正文保留原始記錄。",
 "since_note":"「在架天數」自本專案首次記錄該條目起算（最早 2026-11-01），不等於提供方的上線日期。",
}
T["ja"] = {
 "site_name":"無料LLMレーダー","site_tagline":"毎日検証する無料 LLM API と AI トークン",
 "site_desc":"毎日検証している無料 LLM API と AI トークンの一覧。キー不要ゲートウェイ、登録特典、無料枠を、最終確認日と稼働日数つきで載せています。",
 "nav_home":"ホーム","nav_models":"全項目","nav_daily":"日次アーカイブ","nav_dead":"失敗記録","nav_method":"検証方法",
 "h_home":"今も使える無料 LLM API","h_models":"無料 LLM API 一覧","h_daily":"無料 LLM API の日次変化","h_dead":"使えなくなった無料 LLM API","h_method":"検証のしかた",
 "lbl_total":"項目","lbl_instock":"稼働中","lbl_days":"記録日数","lbl_first_found":"初回確認","lbl_last_verified":"最終確認",
 "lbl_in_stock_days":"稼働日数","lbl_provider":"名称","lbl_type":"種別","lbl_region":"地域","lbl_endpoint":"上流エンドポイント",
 "lbl_quota":"枠","lbl_rpm":"毎分リクエスト","lbl_rpd":"1日リクエスト","lbl_tpm":"毎分トークン","lbl_concurrent":"同時接続",
 "lbl_key":"APIキー","lbl_card":"クレジットカード","lbl_phone":"電話番号","lbl_training":"学習利用","lbl_tos":"規約リスク",
 "lbl_cred":"信頼度","lbl_chain":"サプライチェーン","lbl_notes":"備考","lbl_status":"状態","lbl_sources":"出典",
 "st_active":"有効","st_retired":"終了","st_flapping":"不安定",
 "fm_permanent":"永久無料","fm_rate_limited":"無料（速度制限）","fm_onetime":"一度きりの付与","fm_limited_time":"期間限定",
 "ty_register":"登録無料枠","ty_keyless":"キー不要ゲートウェイ","ty_promo":"キャンペーン","ty_aggregator":"アグリゲータ",
 "yes":"必要","no":"不要","unknown":"非公開",
 "tos_low":"低","tos_mid":"中","tos_high":"高",
 "sec_picks":"本日の狙い目","sec_gateway":"ゲートウェイ稼働状況","sec_structure":"構成","sec_ideas":"気づき","sec_alerts":"注意と終了",
 "daily_index_title":"無料 LLM API の日ごとの変化：新規参入、上限変更、失効と復活を、その時点のHTTPステータスとともに記録。","daily_day_n":"{n} 日目","daily_entries":"その日の項目",
 "view_detail":"詳細","back":"戻る","prev":"前日","next":"翌日","date_label":"日付","source_label":"出典",
 "license_note":"コードは MIT · 直近スナップショットは CC BY 4.0 · 全履歴と API はライセンス制。","disclaimer":"事実とリスクのみを記載します。利用前に提供元ページで確認してください。無料枠は予告なく変更されます。",
 "translated_note":"本ページは機械支援によるローカライズです。英語版が基準です。","english_only":"全文は英語版のみ。",
 "dead_title":"試して失敗したもの", "dead_desc":"使えなくなった無料 LLM API：確定16件、誤判定からの復活2件。いずれも判定の根拠となった探査結果と失効理由を添える。",
 "dead_intro":"否定的な結果こそ最も模倣しにくい。一行ごとに検証の手間がかかっている。",
 "method_title":"検証方法","updated":"更新",
 "search":"検索","all":"すべて","lang_switch":"言語","no_js":"このページは JavaScript なしで読めます。","table_hint":"枠は公称値であり、実測スループットではありません。",
 "zh_source_note":"以下の日次記録の原文は中国語（本プロジェクトの作業言語）です。見出しと数値はローカライズ済みで、本文は原記録のままです。",
 "since_note":"「稼働日数」は本プロジェクトが最初に記録した日（最短でも 2026-11-01）から数えたもので、提供元の提供開始日ではありません。",
}
T["ko"] = {
 "site_name":"무료 LLM 레이더","site_tagline":"매일 검증하는 무료 LLM API와 AI 토큰",
 "site_desc":"매일 검증하는 무료 LLM API와 AI 토큰 목록. 키 없는 게이트웨이, 가입 크레딧, 무료 한도를 마지막 확인일과 유지 일수와 함께 적었습니다.",
 "nav_home":"홈","nav_models":"전체 항목","nav_daily":"일별 아카이브","nav_dead":"실패 기록","nav_method":"검증 방법",
 "h_home":"오늘도 살아 있는 무료 LLM API","h_models":"무료 LLM API 전체","h_daily":"무료 LLM API 일별 변화","h_dead":"작동이 멈춘 무료 LLM API","h_method":"검증 방식",
 "lbl_total":"항목","lbl_instock":"가동 중","lbl_days":"기록 일수","lbl_first_found":"최초 발견","lbl_last_verified":"최종 확인",
 "lbl_in_stock_days":"가동 일수","lbl_provider":"이름","lbl_type":"유형","lbl_region":"지역","lbl_endpoint":"업스트림 엔드포인트",
 "lbl_quota":"할당량","lbl_rpm":"분당 요청","lbl_rpd":"일일 요청","lbl_tpm":"분당 토큰","lbl_concurrent":"동시 연결",
 "lbl_key":"API 키","lbl_card":"신용카드","lbl_phone":"전화번호","lbl_training":"학습 이용","lbl_tos":"약관 위험",
 "lbl_cred":"신뢰도","lbl_chain":"공급망","lbl_notes":"비고","lbl_status":"상태","lbl_sources":"출처",
 "st_active":"유효","st_retired":"종료","st_flapping":"불안정",
 "fm_permanent":"영구 무료","fm_rate_limited":"무료(속도 제한)","fm_onetime":"1회성 제공","fm_limited_time":"기간 한정",
 "ty_register":"가입 무료 티어","ty_keyless":"키 없는 게이트웨이","ty_promo":"프로모션","ty_aggregator":"애그리게이터",
 "yes":"필요","no":"불필요","unknown":"비공개",
 "tos_low":"낮음","tos_mid":"보통","tos_high":"높음",
 "sec_picks":"오늘 가장 쓸 만한 것","sec_gateway":"게이트웨이 상태","sec_structure":"구성","sec_ideas":"아이디어","sec_alerts":"경고와 종료",
 "daily_index_title":"무료 LLM API의 일별 변동: 신규 진입, 한도 변경, 종료와 복구를 당시 HTTP 상태와 함께 기록.","daily_day_n":"{n}일차","daily_entries":"해당일 항목",
 "view_detail":"상세","back":"뒤로","prev":"이전 날","next":"다음 날","date_label":"날짜","source_label":"출처",
 "license_note":"코드는 MIT · 최근 스냅샷은 CC BY 4.0 · 전체 이력과 API는 라이선스 필요.","disclaimer":"사실과 위험만 기술합니다. 사용 전 제공자 페이지에서 확인하세요. 무료 티어는 예고 없이 바뀝니다.",
 "translated_note":"이 페이지는 기계 보조 현지화이며 영어판이 기준입니다.","english_only":"전문은 영어판에서만 제공됩니다.",
 "dead_title":"시도했지만 실패한 것들", "dead_desc":"작동이 멈춘 무료 LLM API: 확정 16건, 오판 후 복구 2건. 각 항목에 판정 근거가 된 탐사 결과와 종료 사유를 붙였다.",
 "dead_intro":"부정적 결과는 모방하기 가장 어렵습니다. 한 줄마다 검증 비용이 들어갑니다.",
 "method_title":"검증 방법","updated":"업데이트",
 "search":"검색","all":"전체","lang_switch":"언어","no_js":"이 페이지는 JavaScript 없이도 읽을 수 있습니다.","table_hint":"할당량은 공개 표기값이며 실측 처리량이 아닙니다.",
 "zh_source_note":"아래 일별 기록의 원문은 중국어(이 프로젝트의 작업 언어)입니다. 제목과 수치는 현지화되었고 본문은 원기록 그대로입니다.",
 "since_note":"'가동 일수'는 이 프로젝트가 해당 항목을 처음 기록한 날(최소 2026-11-01)부터 계산하며, 제공자의 출시일과 같지 않습니다.",
}
T["es"] = {
 "site_name":"Radar LLM gratis","site_tagline":"APIs de LLM gratis y tokens de IA, verificados a diario",
 "site_desc":"APIs de LLM gratis y tokens de IA verificados cada día: pasarelas sin clave, créditos de registro y planes gratuitos, cada uno con su última fecha de comprobación y los días que lleva activo.",
 "nav_home":"Inicio","nav_models":"Todas las entradas","nav_daily":"Archivo diario","nav_dead":"Callejones sin salida","nav_method":"Método",
 "h_home":"APIs de LLM gratis que siguen activas","h_models":"Todas las APIs de LLM gratis","h_daily":"Cambios diarios en las APIs de LLM gratis","h_dead":"APIs de LLM gratis que dejaron de funcionar","h_method":"Cómo verificamos",
 "lbl_total":"Entradas","lbl_instock":"Activas","lbl_days":"Días archivados","lbl_first_found":"Primera vez","lbl_last_verified":"Última comprobación",
 "lbl_in_stock_days":"Días activa","lbl_provider":"Nombre","lbl_type":"Tipo","lbl_region":"Región","lbl_endpoint":"Endpoint de origen",
 "lbl_quota":"Cuota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Concurrentes",
 "lbl_key":"Clave API","lbl_card":"Tarjeta","lbl_phone":"Teléfono","lbl_training":"Usado para entrenar","lbl_tos":"Riesgo de ToS",
 "lbl_cred":"Fiabilidad","lbl_chain":"Cadena de suministro","lbl_notes":"Notas","lbl_status":"Estado","lbl_sources":"Fuentes",
 "st_active":"Activa","st_retired":"Retirada","st_flapping":"Inestable",
 "fm_permanent":"Gratis permanente","fm_rate_limited":"Gratis con límite","fm_onetime":"Crédito único","fm_limited_time":"Por tiempo limitado",
 "ty_register":"Nivel gratis al registrarse","ty_keyless":"Pasarela sin clave","ty_promo":"Promoción","ty_aggregator":"Agregador",
 "yes":"Sí","no":"No","unknown":"No divulgado",
 "tos_low":"Bajo","tos_mid":"Medio","tos_high":"Alto",
 "sec_picks":"Lo mejor para reclamar hoy","sec_gateway":"Estado de pasarelas","sec_structure":"Estructura","sec_ideas":"Ideas","sec_alerts":"Avisos y retiradas",
 "daily_index_title":"Cambios diarios en las API LLM gratuitas: altas, cambios de límite, bajas y recuperaciones, con el estado HTTP de cada día.","daily_day_n":"Día {n}","daily_entries":"Entradas de ese día",
 "view_detail":"Detalle","back":"Volver","prev":"Anterior","next":"Siguiente","date_label":"Fecha","source_label":"Fuente",
 "license_note":"Código MIT · Instantáneas recientes CC BY 4.0 · Historial completo y API bajo licencia.","disclaimer":"Solo hechos y riesgos. Confirma en la página del proveedor antes de confiar en una cuota. Los niveles gratuitos cambian sin aviso.",
 "translated_note":"Página localizada con ayuda automática; la versión en inglés es la referencia.","english_only":"Texto completo solo en inglés.",
 "dead_title":"Lo que probamos y falló", "dead_desc":"API LLM gratuitas que dejaron de funcionar: 16 muertes confirmadas y 2 enterradas por error, cada una con la sonda que lo probó y el motivo.",
 "dead_intro":"Los resultados negativos son lo más difícil de copiar. Cada línea costó una prueba.",
 "method_title":"Método","updated":"Actualizado",
 "search":"Buscar","all":"Todo","lang_switch":"Idioma","no_js":"Esta página se lee sin JavaScript.","table_hint":"Las cuotas son valores publicados, no rendimiento medido.",
 "zh_source_note":"Las entradas diarias siguientes están escritas en chino, el idioma de trabajo del proyecto. Los títulos y las cifras están localizados; el texto es el registro original.",
 "since_note":"Los «días activa» se cuentan desde el primer registro en este proyecto (como muy pronto el 2026-11-01), no desde el lanzamiento del proveedor.",
}
T["fr"] = {
 "site_name":"Radar LLM gratuit","site_tagline":"API LLM gratuites et jetons IA, vérifiés chaque jour",
 "site_desc":"API LLM gratuites et jetons IA vérifiés chaque jour : passerelles sans clé, crédits d'inscription et paliers gratuits, chacun avec sa dernière date de contrôle et son nombre de jours en ligne.",
 "nav_home":"Accueil","nav_models":"Toutes les entrées","nav_daily":"Archives quotidiennes","nav_dead":"Impasses","nav_method":"Méthode",
 "h_home":"Les API LLM gratuites encore ouvertes","h_models":"Toutes les API LLM gratuites","h_daily":"Les changements quotidiens des API LLM gratuites","h_dead":"Les API LLM gratuites qui ont fermé","h_method":"Notre vérification",
 "lbl_total":"Entrées","lbl_instock":"Actives","lbl_days":"Jours archivés","lbl_first_found":"Première vue","lbl_last_verified":"Dernière vérification",
 "lbl_in_stock_days":"Jours d'activité","lbl_provider":"Nom","lbl_type":"Type","lbl_region":"Région","lbl_endpoint":"Point d'accès amont",
 "lbl_quota":"Quota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Connexions",
 "lbl_key":"Clé API","lbl_card":"Carte bancaire","lbl_phone":"Téléphone","lbl_training":"Utilisé pour l'entraînement","lbl_tos":"Risque CGU",
 "lbl_cred":"Fiabilité","lbl_chain":"Chaîne d'approvisionnement","lbl_notes":"Notes","lbl_status":"Statut","lbl_sources":"Sources",
 "st_active":"Active","st_retired":"Retirée","st_flapping":"Instable",
 "fm_permanent":"Gratuit permanent","fm_rate_limited":"Gratuit limité en débit","fm_onetime":"Crédit unique","fm_limited_time":"Durée limitée",
 "ty_register":"Palier gratuit à l'inscription","ty_keyless":"Passerelle sans clé","ty_promo":"Promotion","ty_aggregator":"Agrégateur",
 "yes":"Oui","no":"Non","unknown":"Non communiqué",
 "tos_low":"Faible","tos_mid":"Moyen","tos_high":"Élevé",
 "sec_picks":"À saisir aujourd'hui","sec_gateway":"État des passerelles","sec_structure":"Structure","sec_ideas":"Idées","sec_alerts":"Alertes et retraits",
 "daily_index_title":"Les changements quotidiens des API LLM gratuites : arrivées, nouveaux quotas, pannes et retours, avec le code HTTP du jour.","daily_day_n":"Jour {n}","daily_entries":"Entrées du jour",
 "view_detail":"Détail","back":"Retour","prev":"Précédent","next":"Suivant","date_label":"Date","source_label":"Source",
 "license_note":"Code MIT · Instantanés récents CC BY 4.0 · Historique complet et API sous licence.","disclaimer":"Faits et risques uniquement. Vérifiez sur la page du fournisseur avant de compter sur un quota. Les paliers gratuits changent sans préavis.",
 "translated_note":"Page localisée avec assistance automatique ; la version anglaise fait référence.","english_only":"Texte complet en anglais uniquement.",
 "dead_title":"Ce que nous avons tenté et qui a échoué", "dead_desc":"Les API LLM gratuites qui ont cessé de marcher : 16 morts confirmées et 2 enterrées à tort, avec la sonde qui l'a prouvé et la cause.",
 "dead_intro":"Les résultats négatifs sont les plus difficiles à copier. Chaque ligne a coûté une vérification.",
 "method_title":"Méthode","updated":"Mis à jour",
 "search":"Rechercher","all":"Tout","lang_switch":"Langue","no_js":"Cette page se lit sans JavaScript.","table_hint":"Les quotas sont des valeurs publiées, pas un débit mesuré.",
 "zh_source_note":"Les entrées quotidiennes ci-dessous sont rédigées en chinois, langue de travail du projet. Les titres et les chiffres sont localisés ; le texte reste le relevé d'origine.",
 "since_note":"Les « jours d'activité » sont comptés depuis la première consignation dans ce projet (au plus tôt le 2026-11-01), et non depuis le lancement chez le fournisseur.",
}
T["de"] = {
 "site_name":"Gratis-LLM-Radar","site_tagline":"Kostenlose LLM-APIs und KI-Token, täglich geprüft",
 "site_desc":"Kostenlose LLM-APIs und KI-Token, täglich geprüft: Gateways ohne Schlüssel, Anmeldeguthaben und Gratis-Tarife, jeweils mit letztem Prüfdatum und Zahl der Tage online.",
 "nav_home":"Start","nav_models":"Alle Einträge","nav_daily":"Tagesarchiv","nav_dead":"Sackgassen","nav_method":"Methode",
 "h_home":"Kostenlose LLM-APIs, die noch laufen","h_models":"Alle kostenlosen LLM-APIs","h_daily":"Tägliche Änderungen bei kostenlosen LLM-APIs","h_dead":"Kostenlose LLM-APIs, die nicht mehr laufen","h_method":"Wie wir prüfen",
 "lbl_total":"Einträge","lbl_instock":"Aktiv","lbl_days":"Archivierte Tage","lbl_first_found":"Zuerst gesehen","lbl_last_verified":"Zuletzt geprüft",
 "lbl_in_stock_days":"Tage aktiv","lbl_provider":"Name","lbl_type":"Typ","lbl_region":"Region","lbl_endpoint":"Upstream-Endpunkt",
 "lbl_quota":"Kontingent","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Parallel",
 "lbl_key":"API-Schlüssel","lbl_card":"Kreditkarte","lbl_phone":"Telefon","lbl_training":"Für Training genutzt","lbl_tos":"AGB-Risiko",
 "lbl_cred":"Verlässlichkeit","lbl_chain":"Lieferkette","lbl_notes":"Hinweise","lbl_status":"Status","lbl_sources":"Quellen",
 "st_active":"Aktiv","st_retired":"Ausgelaufen","st_flapping":"Schwankend",
 "fm_permanent":"Dauerhaft kostenlos","fm_rate_limited":"Kostenlos mit Drosselung","fm_onetime":"Einmaliges Guthaben","fm_limited_time":"Zeitlich begrenzt",
 "ty_register":"Gratis-Tarif bei Anmeldung","ty_keyless":"Schlüsselfreies Gateway","ty_promo":"Aktion","ty_aggregator":"Aggregator",
 "yes":"Ja","no":"Nein","unknown":"Nicht angegeben",
 "tos_low":"Niedrig","tos_mid":"Mittel","tos_high":"Hoch",
 "sec_picks":"Heute am besten zu holen","sec_gateway":"Gateway-Zustand","sec_structure":"Struktur","sec_ideas":"Ideen","sec_alerts":"Warnungen und Auslauf",
 "daily_index_title":"Tägliche Änderungen bei kostenlosen LLM-APIs: neue Zugänge, neue Limits, Ausfälle und Rückkehr, jeweils mit dem HTTP-Status des Tages.","daily_day_n":"Tag {n}","daily_entries":"Einträge an diesem Tag",
 "view_detail":"Details","back":"Zurück","prev":"Zurück","next":"Weiter","date_label":"Datum","source_label":"Quelle",
 "license_note":"Code MIT · Aktuelle Momentaufnahmen CC BY 4.0 · Volle Historie und API lizenzpflichtig.","disclaimer":"Nur Fakten und Risiken. Prüfe vor Nutzung die Seite des Anbieters. Gratis-Tarife ändern sich ohne Ankündigung.",
 "translated_note":"Diese Seite ist maschinell unterstützt lokalisiert; die englische Fassung ist maßgeblich.","english_only":"Volltext nur auf Englisch.",
 "dead_title":"Was wir versucht haben und scheiterte", "dead_desc":"Kostenlose LLM-APIs, die nicht mehr laufen: 16 bestätigt tot und 2 zu Unrecht beerdigt, jeweils mit der Sonde und dem Grund.",
 "dead_intro":"Negative Ergebnisse lassen sich am schwersten kopieren. Jede Zeile kostete eine Prüfung.",
 "method_title":"Methode","updated":"Aktualisiert",
 "search":"Suchen","all":"Alle","lang_switch":"Sprache","no_js":"Diese Seite funktioniert ohne JavaScript.","table_hint":"Kontingente sind veröffentlichte Werte, kein gemessener Durchsatz.",
 "zh_source_note":"Die folgenden Tageseinträge sind auf Chinesisch verfasst, der Arbeitssprache des Projekts. Überschriften und Zahlen sind lokalisiert; der Text bleibt das Originalprotokoll.",
 "since_note":"„Tage aktiv“ zählt ab der ersten Erfassung in diesem Projekt (frühestens 2026-11-01), nicht ab dem Start beim Anbieter.",
}
T["pt"] = {
 "site_name":"Radar LLM grátis","site_tagline":"APIs de LLM grátis e tokens de IA, checados todo dia",
 "site_desc":"APIs de LLM grátis e tokens de IA checados todo dia: gateways sem chave, créditos de cadastro e planos gratuitos, cada um com a última data de verificação e os dias no ar.",
 "nav_home":"Início","nav_models":"Todas as entradas","nav_daily":"Arquivo diário","nav_dead":"Ruas sem saída","nav_method":"Método",
 "h_home":"APIs de LLM grátis que ainda funcionam","h_models":"Todas as APIs de LLM grátis","h_daily":"Mudanças diárias nas APIs de LLM grátis","h_dead":"APIs de LLM grátis que pararam de funcionar","h_method":"Como verificamos",
 "lbl_total":"Entradas","lbl_instock":"Ativas","lbl_days":"Dias arquivados","lbl_first_found":"Primeira vez","lbl_last_verified":"Última verificação",
 "lbl_in_stock_days":"Dias ativa","lbl_provider":"Nome","lbl_type":"Tipo","lbl_region":"Região","lbl_endpoint":"Endpoint de origem",
 "lbl_quota":"Cota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Concorrência",
 "lbl_key":"Chave de API","lbl_card":"Cartão de crédito","lbl_phone":"Telefone","lbl_training":"Usado em treino","lbl_tos":"Risco de ToS",
 "lbl_cred":"Confiabilidade","lbl_chain":"Cadeia de suprimentos","lbl_notes":"Notas","lbl_status":"Status","lbl_sources":"Fontes",
 "st_active":"Ativa","st_retired":"Retirada","st_flapping":"Instável",
 "fm_permanent":"Grátis permanente","fm_rate_limited":"Grátis com limite","fm_onetime":"Crédito único","fm_limited_time":"Por tempo limitado",
 "ty_register":"Nível grátis no cadastro","ty_keyless":"Gateway sem chave","ty_promo":"Promoção","ty_aggregator":"Agregador",
 "yes":"Sim","no":"Não","unknown":"Não divulgado",
 "tos_low":"Baixo","tos_mid":"Médio","tos_high":"Alto",
 "sec_picks":"Melhor para resgatar hoje","sec_gateway":"Saúde dos gateways","sec_structure":"Estrutura","sec_ideas":"Ideias","sec_alerts":"Avisos e retiradas",
 "daily_index_title":"Mudanças diárias nas APIs LLM gratuitas: entradas, novos limites, quedas e retornos, com o status HTTP de cada dia.","daily_day_n":"Dia {n}","daily_entries":"Entradas do dia",
 "view_detail":"Detalhes","back":"Voltar","prev":"Anterior","next":"Próximo","date_label":"Data","source_label":"Fonte",
 "license_note":"Código MIT · Instantâneos recentes CC BY 4.0 · Histórico completo e API sob licença.","disclaimer":"Apenas fatos e riscos. Confirme na página do provedor antes de contar com uma cota. Níveis gratuitos mudam sem aviso.",
 "translated_note":"Página localizada com apoio automático; a versão em inglês é a referência.","english_only":"Texto completo apenas em inglês.",
 "dead_title":"O que tentamos e falhou", "dead_desc":"APIs LLM gratuitas que pararam de funcionar: 16 mortes confirmadas e 2 enterradas por engano, cada uma com a sonda e o motivo.",
 "dead_intro":"Resultados negativos são os mais difíceis de copiar. Cada linha custou uma verificação.",
 "method_title":"Método","updated":"Atualizado",
 "search":"Buscar","all":"Tudo","lang_switch":"Idioma","no_js":"Esta página funciona sem JavaScript.","table_hint":"As cotas são valores publicados, não vazão medida.",
 "zh_source_note":"As entradas diárias abaixo estão escritas em chinês, idioma de trabalho do projeto. Títulos e números estão localizados; o texto é o registro original.",
 "since_note":"Os «dias ativa» contam desde o primeiro registro neste projeto (no mínimo 2026-11-01), não desde o lançamento no provedor.",
}
T["ru"] = {
 "site_name":"Радар бесплатных LLM","site_tagline":"Бесплатные LLM API и AI-токены, проверяем ежедневно",
 "site_desc":"Бесплатные LLM API и AI-токены, проверяемые каждый день: шлюзы без ключа, бонусы за регистрацию и бесплатные тарифы, у каждого дата последней проверки и число дней работы.",
 "nav_home":"Главная","nav_models":"Все записи","nav_daily":"Архив по дням","nav_dead":"Тупики","nav_method":"Методика",
 "h_home":"Бесплатные LLM API, которые ещё работают","h_models":"Все бесплатные LLM API","h_daily":"Ежедневные изменения бесплатных LLM API","h_dead":"Бесплатные LLM API, которые перестали работать","h_method":"Как мы проверяем",
 "lbl_total":"Записи","lbl_instock":"Работают","lbl_days":"Дней в архиве","lbl_first_found":"Первое обнаружение","lbl_last_verified":"Последняя проверка",
 "lbl_in_stock_days":"Дней в строю","lbl_provider":"Название","lbl_type":"Тип","lbl_region":"Регион","lbl_endpoint":"Вышестоящий эндпоинт",
 "lbl_quota":"Квота","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Параллельно",
 "lbl_key":"API-ключ","lbl_card":"Карта","lbl_phone":"Телефон","lbl_training":"Идёт в обучение","lbl_tos":"Риск по ToS",
 "lbl_cred":"Достоверность","lbl_chain":"Цепочка поставок","lbl_notes":"Примечания","lbl_status":"Статус","lbl_sources":"Источники",
 "st_active":"Работает","st_retired":"Закрыта","st_flapping":"Нестабильна",
 "fm_permanent":"Бесплатно постоянно","fm_rate_limited":"Бесплатно с лимитом","fm_onetime":"Разовый бонус","fm_limited_time":"Ограничено по времени",
 "ty_register":"Бесплатный тариф при регистрации","ty_keyless":"Шлюз без ключа","ty_promo":"Акция","ty_aggregator":"Агрегатор",
 "yes":"Да","no":"Нет","unknown":"Не раскрыто",
 "tos_low":"Низкий","tos_mid":"Средний","tos_high":"Высокий",
 "sec_picks":"Что взять сегодня","sec_gateway":"Состояние шлюзов","sec_structure":"Структура","sec_ideas":"Идеи","sec_alerts":"Предупреждения и закрытия",
 "daily_index_title":"Ежедневные изменения бесплатных LLM API: новые шлюзы, новые лимиты, отказы и возвраты, с HTTP-статусом того дня.","daily_day_n":"День {n}","daily_entries":"Записей в этот день",
 "view_detail":"Подробнее","back":"Назад","prev":"Раньше","next":"Позже","date_label":"Дата","source_label":"Источник",
 "license_note":"Код MIT · Свежие снимки CC BY 4.0 · Полная история и API по лицензии.","disclaimer":"Только факты и риски. Перед использованием сверьтесь со страницей провайдера. Бесплатные тарифы меняются без предупреждения.",
 "translated_note":"Страница локализована с машинной поддержкой; эталон, английская версия.","english_only":"Полный текст только на английском.",
 "dead_title":"Что мы проверили и что не сработало", "dead_desc":"Бесплатные LLM API, которые перестали работать: 16 подтверждённых и 2 ошибочно похороненных, с зондом и причиной.",
 "dead_intro":"Отрицательные результаты сложнее всего скопировать. Каждая строка стоила одной проверки.",
 "method_title":"Методика","updated":"Обновлено",
 "search":"Поиск","all":"Все","lang_switch":"Язык","no_js":"Страница читается без JavaScript.","table_hint":"Квоты, заявленные значения, а не измеренная пропускная способность.",
 "zh_source_note":"Записи по дням ниже написаны по-китайски, это рабочий язык проекта. Заголовки и числа локализованы, текст остаётся исходным протоколом.",
 "since_note":"«Дней в строю» считается с первого упоминания в этом проекте (не ранее 2026-11-01), а не с запуска у провайдера.",
}
T["ar"] = {
 "site_name":"رادار النماذج المجانية","site_tagline":"واجهات LLM المجانية ورموز AI، تُفحص يوميًا",
 "site_desc":"واجهات LLM المجانية ورموز AI تُفحص كل يوم: بوابات بلا مفاتيح، وأرصدة تسجيل، وطبقات مجانية، ولكل منها تاريخ آخر فحص وعدد الأيام التي ظلّت فيه عاملة.",
 "nav_home":"الرئيسية","nav_models":"كل الإدخالات","nav_daily":"الأرشيف اليومي","nav_dead":"طرق مسدودة","nav_method":"المنهج",
 "h_home":"واجهات LLM المجانية التي ما زالت تعمل","h_models":"كل واجهات LLM المجانية","h_daily":"تغيّرات واجهات LLM المجانية يومًا بيوم","h_dead":"واجهات LLM المجانية التي توقفت","h_method":"كيف نتحقق",
 "lbl_total":"إدخالات","lbl_instock":"تعمل","lbl_days":"أيام مؤرشفة","lbl_first_found":"أول رصد","lbl_last_verified":"آخر تحقق",
 "lbl_in_stock_days":"أيام التشغيل","lbl_provider":"الاسم","lbl_type":"النوع","lbl_region":"المنطقة","lbl_endpoint":"نقطة الوصول الأصلية",
 "lbl_quota":"الحصة","lbl_rpm":"طلبات/دقيقة","lbl_rpd":"طلبات/يوم","lbl_tpm":"رموز/دقيقة","lbl_concurrent":"تزامن",
 "lbl_key":"مفتاح API","lbl_card":"بطاقة ائتمان","lbl_phone":"هاتف","lbl_training":"يُستخدم للتدريب","lbl_tos":"مخاطر الشروط",
 "lbl_cred":"الموثوقية","lbl_chain":"سلسلة التوريد","lbl_notes":"ملاحظات","lbl_status":"الحالة","lbl_sources":"المصادر",
 "st_active":"يعمل","st_retired":"منتهٍ","st_flapping":"متذبذب",
 "fm_permanent":"مجاني دائم","fm_rate_limited":"مجاني مع حدود","fm_onetime":"رصيد لمرة واحدة","fm_limited_time":"لمدة محدودة",
 "ty_register":"طبقة مجانية عند التسجيل","ty_keyless":"بوابة بلا مفتاح","ty_promo":"عرض","ty_aggregator":"مُجمِّع",
 "yes":"نعم","no":"لا","unknown":"غير معلن",
 "tos_low":"منخفض","tos_mid":"متوسط","tos_high":"مرتفع",
 "sec_picks":"الأفضل للاستفادة اليوم","sec_gateway":"حالة البوابات","sec_structure":"البنية","sec_ideas":"أفكار","sec_alerts":"تنبيهات وانتهاءات",
 "daily_index_title":"تغيّرات يومية في واجهات LLM المجانية: إضافات وتعديل حدود وتعطّل وعودة، مع حالة HTTP في ذلك اليوم.","daily_day_n":"اليوم {n}","daily_entries":"إدخالات ذلك اليوم",
 "view_detail":"التفاصيل","back":"رجوع","prev":"السابق","next":"التالي","date_label":"التاريخ","source_label":"المصدر",
 "license_note":"الكود MIT · اللقطات الحديثة CC BY 4.0 · السجل الكامل وواجهة API بترخيص.","disclaimer":"حقائق ومخاطر فقط. تحقق من صفحة المزوّد قبل الاعتماد على أي حصة. تتغير الطبقات المجانية دون إشعار.",
 "translated_note":"هذه الصفحة مُعرَّبة بمساعدة آلية، والنسخة الإنجليزية هي المرجع.","english_only":"النص الكامل بالإنجليزية فقط.",
 "dead_title":"ما جرّبناه ولم ينجح", "dead_desc":"واجهات LLM مجانية توقفت عن العمل: 16 حالة مؤكدة و2 دُفنت خطأً، مع الفحص الذي أثبتها وسبب التوقف.",
 "dead_intro":"النتائج السلبية أصعب ما يمكن تقليده. كل سطر كلّف محاولة تحقق.",
 "method_title":"المنهج","updated":"محدَّث",
 "search":"بحث","all":"الكل","lang_switch":"اللغة","no_js":"تُقرأ هذه الصفحة دون JavaScript.","table_hint":"الحصص قيم معلنة وليست إنتاجية مقيسة.",
 "zh_source_note":"الإدخالات اليومية أدناه مكتوبة بالصينية، وهي لغة عمل المشروع. العناوين والأرقام معرَّبة، والنص هو السجل الأصلي.",
 "since_note":"تُحسب «أيام التشغيل» من أول تسجيل في هذا المشروع (في أقرب تقدير 2026-11-01)، وليس من تاريخ إطلاق المزوّد.",
}
T["he"] = {
 "site_name":"רדאר מודלים חינמיים","site_tagline":"API LLM בחינם ואסימוני AI, נבדקים כל יום",
 "site_desc":"API LLM בחינם ואסימוני AI שנבדקים כל יום: שערים בלי מפתח, זיכויי הרשמה ומסלולים חינמיים, כל אחד עם תאריך הבדיקה האחרון ומספר הימים שבהם פעל.",
 "nav_home":"דף הבית","nav_models":"כל הרשומות","nav_daily":"ארכיון יומי","nav_dead":"מבוי סתום","nav_method":"שיטה",
 "h_home":"API LLM בחינם שעדיין עובדים","h_models":"כל API ה-LLM בחינם","h_daily":"שינויים יומיים ב-API LLM בחינם","h_dead":"API LLM בחינם שהפסיקו לעבוד","h_method":"איך אנחנו מאמתים",
 "lbl_total":"רשומות","lbl_instock":"פעילות","lbl_days":"ימים בארכיון","lbl_first_found":"נצפה לראשונה","lbl_last_verified":"בדיקה אחרונה",
 "lbl_in_stock_days":"ימי פעילות","lbl_provider":"שם","lbl_type":"סוג","lbl_region":"אזור","lbl_endpoint":"נקודת קצה במעלה הזרם",
 "lbl_quota":"מכסה","lbl_rpm":"בקשות/דקה","lbl_rpd":"בקשות/יום","lbl_tpm":"טוקנים/דקה","lbl_concurrent":"במקביל",
 "lbl_key":"מפתח API","lbl_card":"כרטיס אשראי","lbl_phone":"טלפון","lbl_training":"משמש לאימון","lbl_tos":"סיכון תנאים",
 "lbl_cred":"אמינות","lbl_chain":"שרשרת אספקה","lbl_notes":"הערות","lbl_status":"מצב","lbl_sources":"מקורות",
 "st_active":"פעיל","st_retired":"הסתיים","st_flapping":"לא יציב",
 "fm_permanent":"חינם קבוע","fm_rate_limited":"חינם עם הגבלה","fm_onetime":"זיכוי חד־פעמי","fm_limited_time":"לזמן מוגבל",
 "ty_register":"מסלול חינם בהרשמה","ty_keyless":"שער ללא מפתח","ty_promo":"מבצע","ty_aggregator":"מצרף",
 "yes":"כן","no":"לא","unknown":"לא פורסם",
 "tos_low":"נמוך","tos_mid":"בינוני","tos_high":"גבוה",
 "sec_picks":"הכי שווה היום","sec_gateway":"מצב השערים","sec_structure":"מבנה","sec_ideas":"רעיונות","sec_alerts":"התראות וסיומים",
 "daily_index_title":"שינויים יומיים בממשקי LLM חינמיים: תוספות, שינוי מכסות, נפילות וחזרות, עם קוד ה-HTTP של אותו יום.","daily_day_n":"יום {n}","daily_entries":"רשומות באותו יום",
 "view_detail":"פרטים","back":"חזרה","prev":"הקודם","next":"הבא","date_label":"תאריך","source_label":"מקור",
 "license_note":"קוד MIT · תמונות מצב אחרונות CC BY 4.0 · היסטוריה מלאה ו־API ברישיון.","disclaimer":"עובדות וסיכונים בלבד. יש לאמת בעמוד הספק לפני הסתמכות על מכסה. מסלולים חינמיים משתנים בלי הודעה.",
 "translated_note":"הדף תורגם בעזרת מכונה; הגרסה האנגלית היא אמת המידה.","english_only":"הטקסט המלא באנגלית בלבד.",
 "dead_title":"מה ניסינו ולא עבד", "dead_desc":"ממשקי LLM חינמיים שהפסיקו לעבוד: 16 מקרי מוות מאומתים ו-2 שנקברו בטעות, עם הבדיקה והסיבה.",
 "dead_intro":"תוצאות שליליות הן הדבר הקשה ביותר להעתיק. כל שורה עלתה בדיקה אחת.",
 "method_title":"שיטה","updated":"עודכן",
 "search":"חיפוש","all":"הכול","lang_switch":"שפה","no_js":"הדף נקרא גם בלי JavaScript.","table_hint":"מכסות הן ערכים מוצהרים, לא תפוקה נמדדת.",
 "zh_source_note":"הרשומות היומיות שלהלן נכתבו בסינית, שפת העבודה של הפרויקט. הכותרות והמספרים תורגמו; הטקסט נשאר התיעוד המקורי.",
 "since_note":"«ימי פעילות» נספרים מהתיעוד הראשון בפרויקט זה (למוקדם ב-2026-11-01), ולא מתאריך ההשקה של הספק.",
}
T["hi"] = {
 "site_name":"फ़्री LLM रडार","site_tagline":"मुफ़्त LLM API और AI टोकन, रोज़ जाँचे जाते हैं",
 "site_desc":"मुफ़्त LLM API और AI टोकन, रोज़ जाँचे जाते हैं: बिना कुंजी वाले गेटवे, साइनअप क्रेडिट और फ्री टियर, हर एक के साथ आख़िरी जाँच की तारीख़ और कितने दिन से चल रहा है।",
 "nav_home":"होम","nav_models":"सभी प्रविष्टियाँ","nav_daily":"दैनिक संग्रह","nav_dead":"बंद रास्ते","nav_method":"तरीका",
 "h_home":"मुफ़्त LLM API जो आज भी चल रहे हैं","h_models":"सभी मुफ़्त LLM API","h_daily":"मुफ़्त LLM API के रोज़ाना बदलाव","h_dead":"मुफ़्त LLM API जो बंद हो गए","h_method":"हम कैसे जाँचते हैं",
 "lbl_total":"प्रविष्टियाँ","lbl_instock":"सक्रिय","lbl_days":"संग्रहित दिन","lbl_first_found":"पहली बार दिखा","lbl_last_verified":"अंतिम जाँच",
 "lbl_in_stock_days":"सक्रिय दिन","lbl_provider":"नाम","lbl_type":"प्रकार","lbl_region":"क्षेत्र","lbl_endpoint":"अपस्ट्रीम एंडपॉइंट",
 "lbl_quota":"कोटा","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"समवर्ती",
 "lbl_key":"API कुंजी","lbl_card":"क्रेडिट कार्ड","lbl_phone":"फ़ोन","lbl_training":"ट्रेनिंग में उपयोग","lbl_tos":"शर्तों का जोखिम",
 "lbl_cred":"विश्वसनीयता","lbl_chain":"सप्लाई चेन","lbl_notes":"टिप्पणियाँ","lbl_status":"स्थिति","lbl_sources":"स्रोत",
 "st_active":"सक्रिय","st_retired":"बंद","st_flapping":"अस्थिर",
 "fm_permanent":"स्थायी मुफ़्त","fm_rate_limited":"मुफ़्त, दर सीमित","fm_onetime":"एकबारगी क्रेडिट","fm_limited_time":"सीमित समय",
 "ty_register":"साइनअप मुफ़्त टियर","ty_keyless":"बिना-की गेटवे","ty_promo":"प्रचार","ty_aggregator":"एग्रीगेटर",
 "yes":"हाँ","no":"नहीं","unknown":"घोषित नहीं",
 "tos_low":"कम","tos_mid":"मध्यम","tos_high":"उच्च",
 "sec_picks":"आज सबसे काम का","sec_gateway":"गेटवे स्थिति","sec_structure":"संरचना","sec_ideas":"विचार","sec_alerts":"चेतावनी और समाप्ति",
 "daily_index_title":"मुफ़्त LLM API में रोज़ का बदलाव: नए गेटवे, नई सीमाएँ, बंद होना और लौटना, साथ में उस दिन का HTTP स्टेटस।","daily_day_n":"दिन {n}","daily_entries":"उस दिन की प्रविष्टियाँ",
 "view_detail":"विवरण","back":"वापस","prev":"पिछला","next":"अगला","date_label":"तारीख़","source_label":"स्रोत",
 "license_note":"कोड MIT · हाल के स्नैपशॉट CC BY 4.0 · पूरा इतिहास और API लाइसेंस के अधीन।","disclaimer":"केवल तथ्य और जोखिम। किसी कोटा पर भरोसा करने से पहले प्रदाता के पेज पर पुष्टि करें। मुफ़्त टियर बिना सूचना बदलते हैं।",
 "translated_note":"यह पेज मशीन-सहायता से स्थानीयकृत है; अंग्रेज़ी संस्करण मानक है।","english_only":"पूरा पाठ केवल अंग्रेज़ी में।",
 "dead_title":"जो हमने आज़माया और विफल रहा", "dead_desc":"मुफ़्त LLM API जो बंद हो चुके: 16 पुष्ट मौतें और 2 गलत तरीके से दफ़नाए गए, हर एक के साथ जाँच का नतीजा और कारण।",
 "dead_intro":"नकारात्मक नतीजे सबसे कठिन नक़ल होते हैं। हर पंक्ति में एक जाँच लगी है।",
 "method_title":"तरीका","updated":"अद्यतन",
 "search":"खोजें","all":"सभी","lang_switch":"भाषा","no_js":"यह पेज JavaScript के बिना पढ़ा जा सकता है।","table_hint":"कोटा घोषित मान हैं, मापी गई क्षमता नहीं।",
 "zh_source_note":"नीचे दैनिक प्रविष्टियाँ चीनी में लिखी हैं, जो इस परियोजना की कार्यभाषा है। शीर्षक और संख्याएँ स्थानीयकृत हैं; मूल पाठ यथावत है।",
 "since_note":"«सक्रिय दिन» इस परियोजना में पहली प्रविष्टि (सबसे पहले 2026-11-01) से गिने जाते हैं, प्रदाता के लॉन्च से नहीं।",
}
T["th"] = {
 "site_name":"เรดาร์โมเดลฟรี","site_tagline":"LLM API ฟรีและโทเคน AI ตรวจทุกวัน",
 "site_desc":"LLM API ฟรีและโทเคน AI ที่ตรวจทุกวัน: เกตเวย์ไม่ต้องใช้คีย์ เครดิตสมัครสมาชิก และแพ็กเกจฟรี แต่ละรายการบอกวันที่ตรวจล่าสุดและจำนวนวันที่ยังใช้งานได้",
 "nav_home":"หน้าแรก","nav_models":"ทุกรายการ","nav_daily":"คลังรายวัน","nav_dead":"ทางตัน","nav_method":"วิธีการ",
 "h_home":"LLM API ฟรีที่ยังใช้ได้วันนี้","h_models":"LLM API ฟรีทั้งหมด","h_daily":"การเปลี่ยนแปลงรายวันของ LLM API ฟรี","h_dead":"LLM API ฟรีที่เลิกใช้ได้แล้ว","h_method":"เราตรวจอย่างไร",
 "lbl_total":"รายการ","lbl_instock":"ใช้งานอยู่","lbl_days":"วันที่เก็บไว้","lbl_first_found":"พบครั้งแรก","lbl_last_verified":"ตรวจล่าสุด",
 "lbl_in_stock_days":"วันที่ใช้งาน","lbl_provider":"ชื่อ","lbl_type":"ประเภท","lbl_region":"ภูมิภาค","lbl_endpoint":"ปลายทางต้นทาง",
 "lbl_quota":"โควตา","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"พร้อมกัน",
 "lbl_key":"คีย์ API","lbl_card":"บัตรเครดิต","lbl_phone":"โทรศัพท์","lbl_training":"ใช้ฝึกโมเดล","lbl_tos":"ความเสี่ยงข้อตกลง",
 "lbl_cred":"ความน่าเชื่อถือ","lbl_chain":"ห่วงโซ่อุปทาน","lbl_notes":"หมายเหตุ","lbl_status":"สถานะ","lbl_sources":"แหล่งที่มา",
 "st_active":"ใช้งาน","st_retired":"สิ้นสุด","st_flapping":"ไม่เสถียร",
 "fm_permanent":"ฟรีถาวร","fm_rate_limited":"ฟรีแต่จำกัดอัตรา","fm_onetime":"เครดิตครั้งเดียว","fm_limited_time":"จำกัดเวลา",
 "ty_register":"ระดับฟรีเมื่อสมัคร","ty_keyless":"เกตเวย์ไม่ใช้คีย์","ty_promo":"โปรโมชัน","ty_aggregator":"ตัวรวม",
 "yes":"ใช่","no":"ไม่","unknown":"ไม่เปิดเผย",
 "tos_low":"ต่ำ","tos_mid":"กลาง","tos_high":"สูง",
 "sec_picks":"น่าเก็บที่สุดวันนี้","sec_gateway":"สุขภาพเกตเวย์","sec_structure":"โครงสร้าง","sec_ideas":"ไอเดีย","sec_alerts":"แจ้งเตือนและสิ้นสุด",
 "daily_index_title":"การเปลี่ยนแปลงรายวันของ LLM API ฟรี: รายใหม่ ปรับโควตา ล่ม และกลับมา พร้อมสถานะ HTTP ของวันนั้น","daily_day_n":"วันที่ {n}","daily_entries":"รายการของวันนั้น",
 "view_detail":"รายละเอียด","back":"ย้อนกลับ","prev":"ก่อนหน้า","next":"ถัดไป","date_label":"วันที่","source_label":"แหล่งที่มา",
 "license_note":"โค้ด MIT · สแนปช็อตล่าสุด CC BY 4.0 · ประวัติเต็มและ API ต้องขออนุญาต","disclaimer":"ข้อเท็จจริงและความเสี่ยงเท่านั้น โปรดยืนยันที่หน้าผู้ให้บริการก่อนพึ่งพาโควตาใด ๆ ระดับฟรีเปลี่ยนได้โดยไม่แจ้ง",
 "translated_note":"หน้านี้แปลด้วยเครื่องช่วย ฉบับภาษาอังกฤษเป็นมาตรฐาน","english_only":"เนื้อหาเต็มมีเฉพาะภาษาอังกฤษ",
 "dead_title":"สิ่งที่เราลองแล้วไม่สำเร็จ", "dead_desc":"LLM API ฟรีที่หยุดให้บริการ: ยืนยันตาย 16 ราย ฝังผิด 2 ราย พร้อมผลตรวจและสาเหตุที่หยุด",
 "dead_intro":"ผลลัพธ์ด้านลบลอกยากที่สุด แต่ละบรรทัดแลกมาด้วยการตรวจหนึ่งครั้ง",
 "method_title":"วิธีการ","updated":"อัปเดต",
 "search":"ค้นหา","all":"ทั้งหมด","lang_switch":"ภาษา","no_js":"หน้านี้อ่านได้โดยไม่ต้องใช้ JavaScript","table_hint":"โควตาคือค่าที่ประกาศ ไม่ใช่ปริมาณที่วัดได้",
 "zh_source_note":"รายการรายวันด้านล่างเขียนเป็นภาษาจีนซึ่งเป็นภาษาทำงานของโครงการ หัวข้อและตัวเลขแปลแล้ว เนื้อหายังเป็นบันทึกต้นฉบับ",
 "since_note":"«วันที่ใช้งาน» นับจากวันที่โครงการนี้บันทึกครั้งแรก (เร็วสุด 2026-11-01) ไม่ใช่วันเปิดตัวของผู้ให้บริการ",
}
T["vi"] = {
 "site_name":"Ra-đa LLM miễn phí","site_tagline":"API LLM miễn phí và token AI, kiểm tra mỗi ngày",
 "site_desc":"API LLM miễn phí và token AI được kiểm tra mỗi ngày: gateway không cần key, credit khi đăng ký và gói miễn phí, mỗi mục ghi ngày kiểm tra gần nhất và số ngày còn sống.",
 "nav_home":"Trang chủ","nav_models":"Tất cả mục","nav_daily":"Lưu trữ theo ngày","nav_dead":"Đường cụt","nav_method":"Phương pháp",
 "h_home":"API LLM miễn phí còn sống hôm nay","h_models":"Tất cả API LLM miễn phí","h_daily":"Thay đổi hằng ngày của API LLM miễn phí","h_dead":"API LLM miễn phí đã ngừng hoạt động","h_method":"Cách chúng tôi kiểm chứng",
 "lbl_total":"Mục","lbl_instock":"Đang sống","lbl_days":"Ngày đã lưu","lbl_first_found":"Lần đầu thấy","lbl_last_verified":"Kiểm tra cuối",
 "lbl_in_stock_days":"Số ngày sống","lbl_provider":"Tên","lbl_type":"Loại","lbl_region":"Khu vực","lbl_endpoint":"Điểm cuối thượng nguồn",
 "lbl_quota":"Hạn mức","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Đồng thời",
 "lbl_key":"Khoá API","lbl_card":"Thẻ tín dụng","lbl_phone":"Điện thoại","lbl_training":"Dùng để huấn luyện","lbl_tos":"Rủi ro điều khoản",
 "lbl_cred":"Độ tin cậy","lbl_chain":"Chuỗi cung ứng","lbl_notes":"Ghi chú","lbl_status":"Trạng thái","lbl_sources":"Nguồn",
 "st_active":"Đang sống","st_retired":"Đã đóng","st_flapping":"Chập chờn",
 "fm_permanent":"Miễn phí vĩnh viễn","fm_rate_limited":"Miễn phí có giới hạn tốc độ","fm_onetime":"Tín dụng một lần","fm_limited_time":"Có thời hạn",
 "ty_register":"Gói miễn phí khi đăng ký","ty_keyless":"Cổng không cần khoá","ty_promo":"Khuyến mãi","ty_aggregator":"Bộ tổng hợp",
 "yes":"Có","no":"Không","unknown":"Không công bố",
 "tos_low":"Thấp","tos_mid":"Trung bình","tos_high":"Cao",
 "sec_picks":"Đáng lấy nhất hôm nay","sec_gateway":"Tình trạng cổng","sec_structure":"Cơ cấu","sec_ideas":"Ý tưởng","sec_alerts":"Cảnh báo và đóng",
 "daily_index_title":"Thay đổi hằng ngày của LLM API miễn phí: gateway mới, hạn mức mới, chết và sống lại, kèm mã HTTP của ngày đó.","daily_day_n":"Ngày {n}","daily_entries":"Mục trong ngày đó",
 "view_detail":"Chi tiết","back":"Quay lại","prev":"Trước","next":"Sau","date_label":"Ngày","source_label":"Nguồn",
 "license_note":"Mã MIT · Ảnh chụp gần đây CC BY 4.0 · Toàn bộ lịch sử và API cần cấp phép.","disclaimer":"Chỉ nêu sự thật và rủi ro. Hãy xác nhận trên trang nhà cung cấp trước khi dựa vào bất kỳ hạn mức nào. Gói miễn phí thay đổi không báo trước.",
 "translated_note":"Trang này được bản địa hoá có hỗ trợ máy; bản tiếng Anh là chuẩn.","english_only":"Toàn văn chỉ có bằng tiếng Anh.",
 "dead_title":"Những gì đã thử và thất bại", "dead_desc":"LLM API miễn phí đã ngừng hoạt động: 16 ca xác nhận chết và 2 ca chôn nhầm, kèm lần dò đã chứng minh và lý do.",
 "dead_intro":"Kết quả phủ định là thứ khó sao chép nhất. Mỗi dòng đổi bằng một lần kiểm.",
 "method_title":"Phương pháp","updated":"Cập nhật",
 "search":"Tìm","all":"Tất cả","lang_switch":"Ngôn ngữ","no_js":"Trang này đọc được không cần JavaScript.","table_hint":"Hạn mức là giá trị công bố, không phải thông lượng đo được.",
 "zh_source_note":"Các mục theo ngày bên dưới được viết bằng tiếng Trung, ngôn ngữ làm việc của dự án. Tiêu đề và số liệu đã bản địa hoá; phần chữ vẫn là bản ghi gốc.",
 "since_note":"«Số ngày sống» tính từ lần đầu dự án này ghi nhận (sớm nhất 2026-11-01), không phải từ ngày nhà cung cấp ra mắt.",
}
T["id"] = {
 "site_name":"Radar LLM Gratis","site_tagline":"API LLM gratis dan token AI, diperiksa tiap hari",
 "site_desc":"API LLM gratis dan token AI yang diperiksa setiap hari: gateway tanpa kunci, kredit pendaftaran, dan paket gratis, masing-masing dengan tanggal pemeriksaan terakhir dan berapa hari masih hidup.",
 "nav_home":"Beranda","nav_models":"Semua entri","nav_daily":"Arsip harian","nav_dead":"Jalan buntu","nav_method":"Metode",
 "h_home":"API LLM gratis yang masih hidup hari ini","h_models":"Semua API LLM gratis","h_daily":"Perubahan harian API LLM gratis","h_dead":"API LLM gratis yang sudah mati","h_method":"Cara kami memverifikasi",
 "lbl_total":"Entri","lbl_instock":"Aktif","lbl_days":"Hari terarsip","lbl_first_found":"Pertama terlihat","lbl_last_verified":"Terakhir diperiksa",
 "lbl_in_stock_days":"Hari aktif","lbl_provider":"Nama","lbl_type":"Jenis","lbl_region":"Wilayah","lbl_endpoint":"Endpoint hulu",
 "lbl_quota":"Kuota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Bersamaan",
 "lbl_key":"Kunci API","lbl_card":"Kartu kredit","lbl_phone":"Telepon","lbl_training":"Dipakai untuk pelatihan","lbl_tos":"Risiko ketentuan",
 "lbl_cred":"Keterpercayaan","lbl_chain":"Rantai pasok","lbl_notes":"Catatan","lbl_status":"Status","lbl_sources":"Sumber",
 "st_active":"Aktif","st_retired":"Berakhir","st_flapping":"Tidak stabil",
 "fm_permanent":"Gratis permanen","fm_rate_limited":"Gratis dengan batas","fm_onetime":"Kredit sekali","fm_limited_time":"Terbatas waktu",
 "ty_register":"Tier gratis saat daftar","ty_keyless":"Gateway tanpa kunci","ty_promo":"Promosi","ty_aggregator":"Agregator",
 "yes":"Ya","no":"Tidak","unknown":"Tidak diumumkan",
 "tos_low":"Rendah","tos_mid":"Sedang","tos_high":"Tinggi",
 "sec_picks":"Paling layak diambil hari ini","sec_gateway":"Kesehatan gateway","sec_structure":"Struktur","sec_ideas":"Ide","sec_alerts":"Peringatan dan penutupan",
 "daily_index_title":"Perubahan harian LLM API gratis: gateway baru, batas baru, mati dan hidup lagi, dengan status HTTP hari itu.","daily_day_n":"Hari {n}","daily_entries":"Entri hari itu",
 "view_detail":"Detail","back":"Kembali","prev":"Sebelumnya","next":"Berikutnya","date_label":"Tanggal","source_label":"Sumber",
 "license_note":"Kode MIT · Snapshot terbaru CC BY 4.0 · Riwayat penuh dan API perlu lisensi.","disclaimer":"Hanya fakta dan risiko. Pastikan di halaman penyedia sebelum bergantung pada kuota apa pun. Tier gratis berubah tanpa pemberitahuan.",
 "translated_note":"Halaman ini dilokalkan dengan bantuan mesin; versi Inggris adalah acuan.","english_only":"Teks lengkap hanya tersedia dalam bahasa Inggris.",
 "dead_title":"Yang kami coba dan gagal", "dead_desc":"LLM API gratis yang berhenti bekerja: 16 kematian terkonfirmasi dan 2 salah dikubur, lengkap dengan hasil probe dan penyebabnya.",
 "dead_intro":"Hasil negatif paling sulit ditiru. Setiap baris berharga satu kali pemeriksaan.",
 "method_title":"Metode","updated":"Diperbarui",
 "search":"Cari","all":"Semua","lang_switch":"Bahasa","no_js":"Halaman ini terbaca tanpa JavaScript.","table_hint":"Kuota adalah nilai yang diumumkan, bukan throughput terukur.",
 "zh_source_note":"Entri harian di bawah ditulis dalam bahasa Tionghoa, bahasa kerja proyek ini. Judul dan angka sudah dilokalkan; teksnya tetap catatan asli.",
 "since_note":"«Hari aktif» dihitung sejak proyek ini pertama mencatat entri (paling awal 2026-11-01), bukan sejak peluncuran penyedia.",
}
T["tl"] = {
 "site_name":"Free LLM Radar","site_tagline":"Libreng LLM API at AI token, sinusuri araw-araw",
 "site_desc":"Libreng LLM API at AI token na sinusuri araw-araw: mga gateway na walang key, credit sa pag-sign up, at free tier, bawat isa may huling petsa ng pagsusuri at bilang ng araw na buhay pa.",
 "nav_home":"Home","nav_models":"Lahat ng entry","nav_daily":"Araw-araw na archive","nav_dead":"Mga dead end","nav_method":"Paraan",
 "h_home":"Mga libreng LLM API na buhay pa ngayon","h_models":"Lahat ng libreng LLM API","h_daily":"Araw-araw na pagbabago sa libreng LLM API","h_dead":"Mga libreng LLM API na tumigil na","h_method":"Paano namin binibigyang-katunayan",
 "lbl_total":"Mga entry","lbl_instock":"Buhay","lbl_days":"Araw na naka-archive","lbl_first_found":"Unang nakita","lbl_last_verified":"Huling sinuri",
 "lbl_in_stock_days":"Araw na buhay","lbl_provider":"Pangalan","lbl_type":"Uri","lbl_region":"Rehiyon","lbl_endpoint":"Upstream endpoint",
 "lbl_quota":"Quota","lbl_rpm":"RPM","lbl_rpd":"RPD","lbl_tpm":"TPM","lbl_concurrent":"Sabay",
 "lbl_key":"API key","lbl_card":"Credit card","lbl_phone":"Telepono","lbl_training":"Ginagamit sa training","lbl_tos":"Panganib sa ToS",
 "lbl_cred":"Pagkakatiwalaan","lbl_chain":"Supply chain","lbl_notes":"Tala","lbl_status":"Estado","lbl_sources":"Pinagmulan",
 "st_active":"Buhay","st_retired":"Tapos na","st_flapping":"Paundang-undang",
 "fm_permanent":"Libre permanente","fm_rate_limited":"Libre na may limitasyon","fm_onetime":"Isang beses na credit","fm_limited_time":"May takdang panahon",
 "ty_register":"Libreng tier sa sign up","ty_keyless":"Gateway na walang key","ty_promo":"Promosyon","ty_aggregator":"Aggregator",
 "yes":"Oo","no":"Hindi","unknown":"Hindi isinapubliko",
 "tos_low":"Mababa","tos_mid":"Katamtaman","tos_high":"Mataas",
 "sec_picks":"Pinakamainam kunin ngayon","sec_gateway":"Kalusugan ng gateway","sec_structure":"Istraktura","sec_ideas":"Mga ideya","sec_alerts":"Mga alerto at pagtatapos",
 "daily_index_title":"Araw-araw na pagbabago sa libreng LLM API: bagong gateway, bagong limit, pagkamatay at pagbalik, kasama ang HTTP status ng araw na iyon.","daily_day_n":"Araw {n}","daily_entries":"Mga entry noong araw na iyon",
 "view_detail":"Detalye","back":"Bumalik","prev":"Nauna","next":"Susunod","date_label":"Petsa","source_label":"Pinagmulan",
 "license_note":"Code MIT · Pinakabagong snapshot CC BY 4.0 · Buong kasaysayan at API ay may lisensya.","disclaimer":"Fakta at panganib lamang. Tiyakin sa pahina ng provider bago umasa sa anumang quota. Nagbabago ang libreng tier nang walang abiso.",
 "translated_note":"Lokalisado ang pahinang ito gamit ang tulong ng makina; ang bersyong Ingles ang sanggunian.","english_only":"Buong teksto sa Ingles lamang.",
 "dead_title":"Ang sinubukan namin at nabigo", "dead_desc":"Mga libreng LLM API na tumigil: 16 kumpirmadong patay at 2 maling nailibing, kasama ang probe na nagpatunay at ang dahilan.",
 "dead_intro":"Pinakamahirap kopyahin ang negatibong resulta. Bawat linya ay katumbas ng isang pagsusuri.",
 "method_title":"Paraan","updated":"Na-update",
 "search":"Maghanap","all":"Lahat","lang_switch":"Wika","no_js":"Nababasa ang pahinang ito nang walang JavaScript.","table_hint":"Ang quota ay inihayag na halaga, hindi sinukat na throughput.",
 "zh_source_note":"Ang mga talaarawang entry sa ibaba ay nakasulat sa Tsino, ang wikang pantrabaho ng proyektong ito. Naisalokalisa ang mga pamagat at bilang; ang teksto ay orihinal na tala.",
 "since_note":"Ang «araw na buhay» ay binibilang mula nang unang maitala ng proyektong ito (pinakauna 2026-11-01), hindi mula sa paglunsad ng provider.",
}

# 历史 section 标题 → 当前 key 的映射（52 天日报有措辞变体）
SECTION_MAP = {
 "今日最值得领": "sec_picks",
 "免密网关实测": "sec_gateway",
 "网关健康": "sec_gateway",
 "数据分布": "sec_structure",
 "结构分布": "sec_structure",
 "今日灵感与建议": "sec_ideas",
 "今日灵感": "sec_ideas",
 "待核实与失效": "sec_alerts",
 "判据、打假与到期": "sec_alerts",
 "判据与到期": "sec_alerts",
}


def t(lang, key, **kw):
    d = T.get(lang) or T["en"]
    s = d.get(key) or T["en"].get(key) or key
    return s.format(**kw) if kw else s


def section_label(lang, raw_title):
    """把日报里的原始 section 标题映射成目标语言。"""
    for zh, key in SECTION_MAP.items():
        if raw_title.startswith(zh):
            return t(lang, key)
    if raw_title.startswith("网关健康"):
        return t(lang, "sec_gateway")
    return raw_title


if __name__ == "__main__":
    import sys
    missing = []
    for slug, _, _, _ in LANGS:
        if slug not in T:
            missing.append(slug)
            continue
        base = set(T["en"].keys())
        got = set(T[slug].keys())
        if base - got:
            print(f"{slug} 缺: {sorted(base - got)}")
        if got - base:
            print(f"{slug} 多: {sorted(got - base)}")
    print("缺语种:", missing or "无")
    print("语种数:", len(LANGS), "| 词典 key 数:", len(T["en"]))


# ---------- 死路页 v2（2026-12-26）：两栏 + 死因分组 + 更正记录 ----------
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from dead2_i18n import DEAD2 as _DEAD2  # noqa: E402

for _l, _kv in _DEAD2.items():
    T.setdefault(_l, {}).update(_kv)
del _l, _kv

# ---------- 冗余度页（2026-12-26） ----------
from overlap_i18n import OVERLAP as _OVERLAP  # noqa: E402
for _l, _kv in _OVERLAP.items():
    T.setdefault(_l, {}).update(_kv)
del _l, _kv

# ---------- 证据等级（2026-12-26） ----------
from verif_i18n import VERIF as _VERIF  # noqa: E402
for _l, _kv in _VERIF.items():
    T.setdefault(_l, {}).update(_kv)
del _l, _kv

# ---------- 首页 FAQ / 失效说法页 / 死路页正文（2026-12-27） ----------
# 每个 pages_*.py 导出 PAGES = {lang: {key: text}}；英文基准在 pages_en.py。
for _m in ("pages_en", "pages_zh", "pages_ja_ko", "pages_es_fr",
           "pages_de_pt", "pages_ru_ar_he", "pages_hi_th", "pages_vi_id_tl"):
    try:
        _mod = __import__(_m)
    except ImportError:      # 该组译文缺失时不阻断构建，缺的键回落英文
        continue
    for _l, _kv in _mod.PAGES.items():
        T.setdefault(_l, {}).update(_kv)
del _m

# ---------- 代价与判定页用词（2026-12-30） ----------
from i18n_cost import COST_T as _COST  # noqa: E402
for _l, _kv in _COST.items():
    T.setdefault(_l, {}).update(_kv)
del _l, _kv

# ---------- 重置日历页 + 到期性质（2027-01-02） ----------
from i18n_calendar import CAL as _CAL  # noqa: E402
for _l, _kv in _CAL.items():
    T.setdefault(_l, {}).update(_kv)
del _l, _kv
