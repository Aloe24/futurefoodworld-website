# Erzeugt die Artikelseiten "Solein Inside" (DE, EN, KR).
# Aufruf aus dem Repo-Stamm: python3 tools/build_solein.py
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://www.futurefoodworld.com"
ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%23cb0b82'/%3E"
        "%3Ctext x='14' y='48' font-family='Arial' font-size='46' font-weight='bold' fill='%23f5cb01'%3EF%3C/text%3E%3C/svg%3E")

DE = dict(
    heads={1: 'Weltraumtechnik als Verkaufsargument', 2: 'Ballaststoffe als Vorteil gegenüber Whey', 4: 'Die zweite Fabrik als nächster Schritt'},
    lang="de", dir="de/solein-inside", robots=True, home="../../de/", nav_label="Sprache",
    nav=[("../../solein-inside/", "en", "EN"), ("../../kr/solein-inside/", "ko", "KR"), ("../../ar/solein-inside/", "ar", "AR")],
    title="Solein Inside – FutureFoodWorld",
    desc="Wie Solar Foods mit Rückenwind aus der EU und Ingredient Branding sein CO₂-Protein Solein aufwertet. Interview mit CFO Ilkka Saura.",
    eyebrow="Im Fokus", h1="Solein Inside",
    lead="Solar Foods hat kürzlich eine positive Sicherheitsbewertung der EFSA für sein „CO₂-Protein“ erhalten. Jetzt arbeitet das finnische Unternehmen daran, sein Produkt „Solein“ mittels Ingredient Branding auf den Verpackungen der industriellen Kunden zu etablieren.",
    byline="Von Arne Löffel",
    hero_alt="Solein-Proteinpulver", hero_cap="Mit NASA-Weltraumtechnik produzieren Bakterien Protein aus CO₂. Foto: Solar Foods",
    portrait_alt="Ilkka Saura", portrait_cap="Ilkka Saura, CFO von Solar Foods. Foto: Solar Foods",
    first="Dolby Atmos, Gore-Tex, NutraSweet und nicht zuletzt Intel: Manche Anbieter von Technologien, Bauteilen oder Inhaltsstoffen haben es geschafft, ihre Produkte so prominent in den Köpfen zu verankern, dass ihre Verwendung zum eigenen Qualitätsmerkmal wird. Dieses nicht ganz unbescheidene Ziel verfolgt auch das finnische Unternehmen Solar Foods mit seiner proteinreichen Zutat „Solein“, deren Verzehr von der Europäischen Behörde für Lebensmittelsicherheit (EFSA) als sicher eingestuft wurde.",
    cont="Solar Foods rechnet mit einer finalen Marktzulassung im Sommer 2027. Dafür stehen noch die Abstimmung im zuständigen Ausschuss der Mitgliedstaaten und die abschließende Zulassung durch die EU-Kommission aus. In Singapur und den USA ist Solein bereits erhältlich.",
    paras=[
        "Mit der positiven EFSA-Sicherheitsbewertung in der Tasche bereitet Solar Foods nun also den Eintritt in den EU-Markt vor – und Solar-Foods-CFO Ilkka Saura sieht viele Gründe, warum Solein das „Intel Inside“ der Food-Branche werden könnte. „Dazu haben wir mit potenziellen Kunden in Europa umfangreiche Untersuchungen durchgeführt. Die Daten zeigen, dass Verbraucher bereit sind, zu Produkten auf Solein-Basis zu wechseln, wenn Solein ausdrücklich als Zutat genannt wird“, berichtet Saura gegenüber Lebensmittel Praxis. Der größte Anteilseigner, der traditionsreiche finnische Lebensmittelkonzern Fazer, habe bereits angekündigt, entsprechende Solein-Produkte auf den Markt bringen zu wollen.",
        "Das mögliche Potenzial von Solein als „Branded Ingredient“ hat laut Saura viele Gründe. Da sei natürlich die besondere Herstellungsmethode, die dem Produkt auch die Beinamen „Space-Protein“, „CO₂-Protein“ oder „Luft-Protein“ eingebracht hat: Der von Solar Foods eingesetzte Bakterienstamm Xanthobacter sp. SoF1 nutzt Wasserstoff als Energie- und CO₂ als Kohlenstoffquelle. Hinzu kommen weitere Nährstoffe und Mineralien. Die gewonnene Biomasse wird aufbereitet und zu einem proteinreichen Pulver getrocknet. Ein ähnliches Prinzip wurde bereits in der NASA-Weltraumforschung der 1960er- und 1970er-Jahre untersucht: Ausgeatmetes CO₂ sollte mithilfe von Bakterien zur Nahrungsproduktion genutzt werden – die Grundlage für Solar Foods.",
        "Neben der Technologie nennt Saura die Nährwerte als zentrales Argument – zusätzlich zu den Erwartungen an Geschmack und Textur. Als wichtigste Vergleichsgröße dient ihm Molkenprotein, im Handel auch als Whey-Protein bekannt. Auch hier gibt sich der CFO selbstbewusst: „Wir sehen Solein als überlegen gegenüber Whey an“, sagt er. Aminosäureprofil und Proteingehalt seien vergleichbar, hinzu kämen bei Solein aber Ballaststoffe. „Die machen zehn Prozent der Trockenmasse aus, während Whey überhaupt keine enthält. 40 Prozent der Ballaststoffe in Solein sind Beta-Glucane. Das ist ein sehr wichtiges Nutzenargument“, sagt Saura. Eine bekannte Gesundheitswirkung von Beta-Glucanen aus Hafer und Gerste ist etwa die Regulation von Cholesterin. Außerdem hat Solein laut Saura ein „sehr gesundes Fettsäureprofil, ähnlich dem von Olivenöl und Avocado, sowie Mineralstoffe und Vitamine“.",
        "Auch für die Hersteller selbst habe die Verwendung von Solein Vorteile gegenüber Whey: Saura verweist auf starke Preissteigerungen bei Molkenprotein in den vergangenen zwei Jahren. Als wesentlichen Treiber sieht er eine strukturell wachsende Nachfrage durch den Gesundheits- und Proteintrend, die auf ein begrenztes Angebot treffe. Solar Foods biete Solein daher derzeit mit einem kleinen Preisabschlag gegenüber Molkenprotein an und wolle zugleich konstante Qualität gewährleisten. Der Geschmack von Whey variiere hingegen je nach Herkunft: Molkenprotein aus der Cheddar-Produktion unterscheide sich beispielsweise von dem aus der Mozzarella-Produktion.",
        "Der nächste wichtige Schritt für Solar Foods sei nun der Ausbau der Produktionskapazitäten. An anderer Stelle hatte Solar-Foods-CEO Rami Jokela berichtet, dass das Unternehmen Anfragen aus mehr als 40 Ländern im Zusammenhang mit möglichen Produktionsstätten erhalten habe. Kurzfristig sei aber das Ziel, den Bedarf an Solein aus eigenen Produktionsstätten zu decken. Zu einem späteren Zeitpunkt sei aber auch denkbar, die Technologie an andere Hersteller zu lizenzieren.",
        "Laut Saura muss Solar Foods Technologie, Vermarktung und Finanzierung so zusammenführen, dass im Laufe des kommenden Jahres die Investitionsentscheidung für eine zweite Fabrik getroffen werden kann. Der Finanzierungsplan besteht aus zwei Teilen: einer Finanzierung über die Unternehmensbilanz von Solar Foods und Beiträgen strategischer Partner, die bestimmte Teile der Anlage übernehmen sollen. Von dem rund 190 Millionen Euro umfassenden Finanzierungsrahmen über die Unternehmensbilanz seien inzwischen etwa 70 Prozent gesichert. Den noch offenen Teil wolle Solar Foods bei privaten Finanzinstituten, Kreditgebern und weiteren Eigenkapitalinvestoren einwerben. Über die endgültige Aufteilung sei noch nicht entschieden.",
        "Zentrale Voraussetzung, insbesondere für Kreditgeber, seien ausreichende freie Cashflows zur Rückzahlung der Schulden. „Die Frage lautet also: Wie viel Fremdkapital lassen Rentabilität und freie Cashflows zu?“, erklärt Saura. Unverbindliche Absichtserklärungen potenzieller Kunden deckten nach seinen Angaben bereits die gesamte Produktionskapazität der nächsten Fabrik ab. Diese müssten jedoch erst in verbindliche Abnahmezusagen umgewandelt werden.",
    ],
    cta="Jede Woche das Wichtigste zur Zukunft der Lebensmittel: The Brief.", cta_btn="Kostenlos abonnieren", cta_href="../../de/#signup",
    foot_brand="FutureFoodWorld · The Brief", foot_links=[("../../impressum.html", "Impressum"), ("../../datenschutz.html", "Datenschutz")],
)

EN = dict(
    heads={1: 'Space technology as a selling point', 2: 'Fibre as an edge over whey', 4: 'A second factory as the next step'},
    lang="en", dir="solein-inside", robots=False, home="../", nav_label="Language",
    nav=[("../kr/solein-inside/", "ko", "KR"), ("../ar/solein-inside/", "ar", "AR")],
    title="Solein Inside – FutureFoodWorld",
    desc="How Solar Foods is using EU momentum and ingredient branding to build value for its CO₂ protein Solein. Interview with CFO Ilkka Saura.",
    eyebrow="In focus", h1="Solein Inside",
    lead="Solar Foods recently received a positive safety assessment from EFSA for its “CO₂ protein”. Now the Finnish company is working to establish its product Solein on its industrial customers’ packaging through ingredient branding.",
    byline="By Arne Löffel",
    hero_alt="Solein protein powder", hero_cap="Bacteria produce protein from CO₂ using technology rooted in NASA space research. Photo: Solar Foods",
    portrait_alt="Ilkka Saura", portrait_cap="Ilkka Saura, CFO of Solar Foods. Photo: Solar Foods",
    first="Dolby Atmos, Gore-Tex, NutraSweet and, not least, Intel: some suppliers of technologies, components or ingredients have managed to anchor their products so firmly in people’s minds that using them becomes a mark of quality in its own right. The Finnish company Solar Foods is pursuing this not exactly modest goal with its protein-rich ingredient Solein, which the European Food Safety Authority (EFSA) has assessed as safe to eat.",
    cont="Solar Foods expects final market authorisation in summer 2027. Before that, the vote in the competent committee of the member states and final approval by the European Commission are still pending. Solein is already available in Singapore and the US.",
    paras=[
        "With the positive EFSA safety assessment in its pocket, Solar Foods is now preparing to enter the EU market – and CFO Ilkka Saura sees many reasons why Solein could become the “Intel Inside” of the food industry. “We have carried out extensive research with potential customers in Europe. The data show that consumers are willing to switch to Solein-based products if Solein is explicitly named as an ingredient,” Saura told the German trade magazine Lebensmittel Praxis. The largest shareholder, the long-established Finnish food group Fazer, has already announced plans to launch Solein products, he said.",
        "According to Saura, there are many reasons for Solein’s potential as a branded ingredient. First, there is the special production method, which has earned the product nicknames such as “space protein”, “CO₂ protein” or “air protein”: the bacterial strain Xanthobacter sp. SoF1 used by Solar Foods uses hydrogen as its energy source and CO₂ as its carbon source. Other nutrients and minerals are added. The resulting biomass is processed and dried into a protein-rich powder. A similar principle was explored in NASA space research in the 1960s and 1970s: exhaled CO₂ was to be turned into food with the help of bacteria – the basis for Solar Foods.",
        "Besides the technology, Saura cites nutritional value as a key argument – in addition to expectations regarding taste and texture. His most important benchmark is whey protein. Here, too, the CFO is confident: “We see Solein as superior to whey,” he says. The amino acid profile and protein content are comparable, he says, but Solein also contains dietary fibre. “Fibre makes up ten percent of the dry matter, whereas whey contains none at all. 40 percent of the fibre in Solein is beta-glucan. That is a very important benefit,” says Saura. One known health effect of beta-glucans from oats and barley, for example, is the regulation of cholesterol. According to Saura, Solein also has a “very healthy fatty acid profile, similar to that of olive oil and avocado, as well as minerals and vitamins”.",
        "Using Solein also has advantages over whey for manufacturers themselves, he says. Saura points to sharp price increases for whey protein over the past two years. He sees the main driver as structurally growing demand from the health and protein trend meeting limited supply. Solar Foods is therefore currently offering Solein at a small discount to whey protein while aiming to guarantee consistent quality. The taste of whey, by contrast, varies with its origin: whey protein from cheddar production, for example, differs from that from mozzarella production.",
        "The next important step for Solar Foods is to expand production capacity. Elsewhere, CEO Rami Jokela had reported that the company had received enquiries from more than 40 countries about possible production sites. In the short term, however, the aim is to meet demand for Solein from its own production sites. At a later stage, licensing the technology to other manufacturers is also conceivable.",
        "According to Saura, Solar Foods must bring together technology, marketing and financing so that the investment decision for a second factory can be taken in the course of next year. The financing plan has two parts: financing via Solar Foods’ balance sheet and contributions from strategic partners who are to take on certain parts of the plant. Of the balance-sheet financing framework of around 190 million euros, about 70 percent has now been secured. Solar Foods intends to raise the remainder from private financial institutions, lenders and further equity investors. No decision has yet been made on the final split.",
        "A key prerequisite, especially for lenders, is sufficient free cash flow to repay the debt. “So the question is: how much debt do profitability and free cash flows allow?” Saura explains. According to him, non-binding letters of intent from potential customers already cover the entire production capacity of the next factory. These still have to be converted into binding offtake commitments, however.",
    ],
    cta="The most important news on the future of food, every week: The Brief.", cta_btn="Subscribe for free", cta_href="../#signup",
    foot_brand="FutureFoodWorld · The Brief", foot_links=[("../impressum.html", "Imprint"), ("../datenschutz.html", "Privacy")],
)

KR = dict(
    heads={1: '판매 포인트가 된 우주 기술', 2: '유청과 차별화되는 식이섬유', 4: '다음 단계는 두 번째 공장'},
    lang="ko", dir="kr/solein-inside", robots=False, home="../../kr/", nav_label="언어",
    nav=[("../../solein-inside/", "en", "EN"), ("../../ar/solein-inside/", "ar", "AR")],
    title="Solein Inside – 퓨처푸드월드",
    desc="Solar Foods가 EU 시장 진출과 인그리디언트 브랜딩으로 CO₂ 단백질 Solein의 가치를 높이는 방법. 일카 사우라 CFO 인터뷰.",
    eyebrow="집중 조명", h1="Solein Inside",
    lead="Solar Foods가 최근 이른바 ‘CO₂ 단백질’에 대해 유럽식품안전청(EFSA)으로부터 긍정적인 안전성 평가를 받았다. 이 핀란드 기업은 이제 인그리디언트 브랜딩(ingredient branding)을 통해 자사 제품 Solein을 기업 고객사의 제품 포장에 내세우는 작업에 나섰다.",
    byline="글 아르네 뢰펠",
    hero_alt="Solein 단백질 분말", hero_cap="NASA 우주 연구에서 출발한 기술로 박테리아가 CO₂를 단백질로 전환한다. 사진: Solar Foods",
    portrait_alt="일카 사우라", portrait_cap="일카 사우라 Solar Foods 최고재무책임자(CFO). 사진: Solar Foods",
    first="Dolby Atmos, Gore-Tex, NutraSweet, 그리고 Intel. 기술·부품·원료를 공급하는 일부 기업은 자사 제품을 소비자의 머릿속에 강하게 각인시켜, 그 제품을 썼다는 사실 자체가 품질의 증표가 되도록 만들었다. 핀란드 기업 Solar Foods도 고단백 원료 Solein으로 결코 작지 않은 이 목표를 좇고 있다. 유럽식품안전청(EFSA)은 Solein이 섭취해도 안전하다고 평가했다.",
    cont="Solar Foods는 2027년 여름 최종 시장 승인을 받을 것으로 예상한다. 이를 위해서는 회원국 소관 위원회의 표결과 EU 집행위원회의 최종 승인이 남아 있다. Solein은 싱가포르와 미국에서는 이미 판매되고 있다.",
    paras=[
        "EFSA의 긍정적인 안전성 평가를 손에 쥔 Solar Foods는 이제 EU 시장 진출을 준비하고 있다. 일카 사우라(Ilkka Saura) 최고재무책임자(CFO)는 Solein이 식품 업계의 ‘인텔 인사이드’가 될 수 있는 이유가 많다고 본다. 사우라는 독일 식품유통 전문지 레벤스미텔 프락시스(Lebensmittel Praxis)와의 인터뷰에서 “유럽의 잠재 고객들과 폭넓은 조사를 진행했다. 데이터에 따르면 Solein이 원료로 명시될 경우 소비자들은 Solein 기반 제품으로 바꿀 의향이 있다”고 말했다. 그에 따르면 최대 주주인 핀란드의 전통 있는 식품 기업 파제르(Fazer)도 Solein 제품을 출시하겠다고 이미 밝혔다.",
        "사우라는 Solein이 ‘브랜드 원료’로서 잠재력을 갖는 이유가 여러 가지라고 말한다. 우선 독특한 생산 방식이 있다. 이 때문에 Solein에는 ‘우주 단백질’, ‘CO₂ 단백질’, ‘공기 단백질’ 같은 별칭이 붙었다. Solar Foods가 사용하는 박테리아 균주 크산토박터(Xanthobacter sp. SoF1)는 수소를 에너지원으로, CO₂를 탄소원으로 이용한다. 여기에 다른 영양소와 미네랄이 더해진다. 이렇게 얻은 바이오매스를 가공해 고단백 분말로 건조한다. 비슷한 원리는 이미 1960~70년대 미국 항공우주국(NASA)의 우주 연구에서 검토된 바 있다. 사람이 내쉰 CO₂를 박테리아를 이용해 식량 생산에 활용하려는 구상으로, 이것이 Solar Foods의 토대가 됐다.",
        "사우라는 기술과 함께, 맛과 식감에 대한 기대 외에도 영양가를 핵심 논거로 든다. 그가 가장 중요한 비교 대상으로 삼는 것은 유청단백질(웨이 프로틴)이다. 여기서도 그는 자신감을 보인다. “우리는 Solein이 유청보다 우수하다고 본다”는 것이다. 아미노산 구성과 단백질 함량은 비슷하지만 Solein에는 식이섬유가 더해진다고 그는 설명한다. “식이섬유는 건조 중량의 10%를 차지하는 반면, 유청에는 전혀 없다. Solein에 든 식이섬유의 40%는 베타글루칸이다. 이는 매우 중요한 장점이다.” 귀리와 보리에서 얻는 베타글루칸의 잘 알려진 건강 효과로는 콜레스테롤 조절 등이 있다. 사우라에 따르면 Solein은 “올리브유나 아보카도와 비슷한 매우 건강한 지방산 구성을 갖췄고, 미네랄과 비타민도 함유하고 있다”.",
        "사우라는 제조업체 입장에서도 Solein이 유청보다 유리하다고 말한다. 그는 지난 2년간 유청단백질 가격이 크게 올랐다는 점을 지적한다. 건강·단백질 트렌드로 수요가 구조적으로 늘어나는 반면 공급은 제한적이라는 것이 주된 원인이라는 분석이다. 이에 따라 Solar Foods는 현재 Solein을 유청단백질보다 약간 낮은 가격에 공급하면서 일정한 품질을 보장하겠다는 방침이다. 반면 유청의 맛은 원산지에 따라 달라진다. 예컨대 체다 치즈 생산에서 나온 유청단백질과 모차렐라 생산에서 나온 것은 맛이 다르다.",
        "Solar Foods의 다음 핵심 과제는 생산 능력 확대다. 라미 요켈라(Rami Jokela) 최고경영자(CEO)는 앞서 다른 자리에서 40개국 이상으로부터 생산 시설과 관련한 문의를 받았다고 밝힌 바 있다. 다만 단기적으로는 자체 생산 시설로 Solein 수요를 충당하는 것이 목표다. 이후에는 다른 제조업체에 기술을 라이선스하는 방안도 생각해 볼 수 있다고 한다.",
        "사우라에 따르면 Solar Foods는 내년 중 두 번째 공장에 대한 투자 결정을 내릴 수 있도록 기술, 마케팅, 자금 조달을 하나로 묶어야 한다. 자금 조달 계획은 두 부분으로 이뤄진다. Solar Foods의 재무상태표를 통한 조달과, 공장의 일부를 맡을 전략적 파트너들의 기여다. 재무상태표를 통한 약 1억 9,000만 유로 규모의 조달 계획 가운데 현재 약 70%가 확보됐다. 나머지는 민간 금융기관, 대출 기관, 추가 지분 투자자로부터 유치할 계획이다. 최종 배분은 아직 결정되지 않았다.",
        "특히 대출 기관에게 핵심 전제 조건은 부채를 상환할 수 있을 만큼 충분한 잉여현금흐름이다. 사우라는 “결국 문제는 수익성과 잉여현금흐름이 얼마만큼의 차입을 허용하느냐”라고 설명한다. 그에 따르면 잠재 고객들의 구속력 없는 의향서가 이미 다음 공장의 생산 능력 전체를 채우고 있다. 다만 이를 구속력 있는 구매 약정으로 전환해야 한다.",
    ],
    cta="미래 식품에 관한 핵심 소식을 매주 받아보세요: 더 브리프.", cta_btn="무료로 구독하기", cta_href="../../kr/#signup",
    foot_brand="퓨처푸드월드 · 더 브리프", foot_links=[("../../impressum.html", "Impressum"), ("../../datenschutz.html", "개인정보 처리방침")],
)

AR = dict(
    heads={1: 'تقنية الفضاء ميزةٌ تسويقية', 2: 'الألياف الغذائية تفوّقٌ على الواي', 4: 'المصنع الثاني هو الخطوة التالية'},
    lang="ar", textdir="rtl", dir="ar/solein-inside", robots=False, home="../../ar/", nav_label="اللغة",
    nav=[("../../solein-inside/", "en", "EN"), ("../../kr/solein-inside/", "ko", "KR")],
    title="Solein Inside – فيوتشر فود وورلد",
    desc="كيف تعزّز Solar Foods قيمة بروتين ثاني أكسيد الكربون Solein بفضل الزخم الأوروبي واستراتيجية العلامة المكوِّنة. حوار مع المدير المالي إيلكا ساورا.",
    eyebrow="في دائرة الضوء", h1="Solein Inside",
    lead="حصلت شركة Solar Foods مؤخرًا على تقييم إيجابي للسلامة من الهيئة الأوروبية لسلامة الأغذية (EFSA) لـ«بروتين ثاني أكسيد الكربون» الذي تنتجه. وتعمل الشركة الفنلندية الآن على ترسيخ منتجها Solein على عبوات عملائها من الشركات الصناعية عبر استراتيجية العلامة المكوِّنة (Ingredient Branding).",
    byline="بقلم أرنه لوفل",
    hero_alt="مسحوق بروتين Solein", hero_cap="باستخدام تقنية مستمدة من أبحاث الفضاء في ناسا، تنتج البكتيريا البروتين من ثاني أكسيد الكربون. الصورة: Solar Foods",
    portrait_alt="إيلكا ساورا", portrait_cap="إيلكا ساورا، المدير المالي لشركة Solar Foods. الصورة: Solar Foods",
    first="Dolby Atmos وGore-Tex وNutraSweet، وأخيرًا وليس آخرًا Intel: نجح بعض مورّدي التقنيات والمكوّنات والمواد في ترسيخ منتجاتهم في أذهان الناس إلى حدّ أن استخدامها أصبح في حد ذاته علامةً على الجودة. وهذا الهدف غير المتواضع هو ما تسعى إليه أيضًا الشركة الفنلندية Solar Foods بمكوّنها الغني بالبروتين Solein، الذي صنّفت الهيئة الأوروبية لسلامة الأغذية (EFSA) تناوله على أنه آمن.",
    cont="تتوقع Solar Foods الحصول على الترخيص النهائي لطرح Solein في السوق في صيف 2027. ولا يزال ذلك بانتظار تصويت اللجنة المختصة التي تضم الدول الأعضاء، ثم الموافقة النهائية من المفوضية الأوروبية. ويتوفر Solein بالفعل في سنغافورة والولايات المتحدة.",
    paras=[
        "بعد حصولها على التقييم الإيجابي من EFSA، تستعد Solar Foods الآن لدخول سوق الاتحاد الأوروبي، ويرى مديرها المالي إيلكا ساورا (Ilkka Saura) أسبابًا كثيرة تجعل Solein مرشحًا ليصبح «Intel Inside» صناعة الأغذية. ويقول ساورا لمجلة «Lebensmittel Praxis» الألمانية المتخصصة: «أجرينا لهذا الغرض دراسات موسّعة مع عملاء محتملين في أوروبا. وتُظهر البيانات أن المستهلكين مستعدون للتحول إلى منتجات قائمة على Solein إذا ذُكر Solein صراحةً بوصفه أحد المكوّنات». ووفقًا له، أعلنت مجموعة الأغذية الفنلندية العريقة Fazer، وهي أكبر المساهمين، بالفعل عزمها طرح منتجات تحتوي على Solein في الأسواق.",
        "يرى ساورا أن لإمكانات Solein بوصفه «مكوّنًا ذا علامة تجارية» أسبابًا عديدة، في مقدمتها طريقة الإنتاج الخاصة التي أكسبت المنتج ألقابًا مثل «بروتين الفضاء» و«بروتين ثاني أكسيد الكربون» و«بروتين الهواء»: إذ تستخدم سلالة البكتيريا Xanthobacter sp. SoF1 التي تعتمد عليها Solar Foods الهيدروجين مصدرًا للطاقة وثاني أكسيد الكربون مصدرًا للكربون، وتُضاف إليها عناصر غذائية ومعادن أخرى. ثم تُعالَج الكتلة الحيوية الناتجة وتُجفَّف لتصبح مسحوقًا غنيًا بالبروتين. وقد دُرس مبدأ مشابه في أبحاث الفضاء لدى وكالة ناسا في ستينيات القرن الماضي وسبعينياته، إذ كان الهدف استخدام ثاني أكسيد الكربون الذي يزفره الإنسان لإنتاج الغذاء بمساعدة البكتيريا، وهو الأساس الذي قامت عليه Solar Foods.",
        "إلى جانب التقنية، يذكر ساورا القيمة الغذائية حجةً محورية، إضافةً إلى التوقعات المتعلقة بالمذاق والقوام. ويُعدّ بروتين مصل اللبن (الواي) أهم معيار للمقارنة لديه. وهنا أيضًا يبدو المدير المالي واثقًا، إذ يقول: «نرى أن Solein يتفوق على الواي». ويضيف أن تركيبة الأحماض الأمينية ونسبة البروتين متقاربتان، غير أن Solein يحتوي أيضًا على ألياف غذائية: «فهي تشكّل عشرة في المئة من المادة الجافة، في حين لا يحتوي الواي على أي ألياف على الإطلاق. و40 في المئة من الألياف في Solein هي بيتا غلوكان. وهذه حجة مهمة جدًا من حيث الفائدة»، بحسب ساورا. ومن التأثيرات الصحية المعروفة لبيتا غلوكان المستخلص من الشوفان والشعير مثلًا تنظيم مستوى الكوليسترول. ووفقًا لساورا، يتمتع Solein أيضًا «بتركيبة أحماض دهنية صحية جدًا، تشبه تلك الموجودة في زيت الزيتون والأفوكادو، إضافةً إلى المعادن والفيتامينات».",
        "ويرى ساورا أن لاستخدام Solein مزايا مقارنةً بالواي للمصنّعين أنفسهم أيضًا، مشيرًا إلى الارتفاع الحاد في أسعار بروتين مصل اللبن خلال العامين الماضيين. ويعزو ذلك أساسًا إلى طلب متنامٍ هيكليًا بفعل الاتجاه نحو الصحة والبروتين، يقابله عرض محدود. ولذلك تقدّم Solar Foods حاليًا Solein بسعر أقل قليلًا من بروتين مصل اللبن، وتسعى في الوقت نفسه إلى ضمان جودة ثابتة. أما مذاق الواي فيختلف بحسب مصدره: فبروتين مصل اللبن الناتج عن إنتاج جبن الشيدر يختلف مثلًا عن ذلك الناتج عن إنتاج الموتزاريلا.",
        "الخطوة المهمة التالية لـSolar Foods هي توسيع الطاقة الإنتاجية. وكان الرئيس التنفيذي للشركة رامي يوكيلا (Rami Jokela) قد ذكر في مناسبة أخرى أن الشركة تلقّت استفسارات من أكثر من 40 دولة بشأن مواقع إنتاج محتملة. غير أن الهدف على المدى القصير هو تلبية الطلب على Solein من مواقع الإنتاج الخاصة بالشركة. ولاحقًا، يمكن أيضًا التفكير في منح تراخيص التقنية لمصنّعين آخرين.",
        "ووفقًا لساورا، يتعين على Solar Foods أن توفّق بين التقنية والتسويق والتمويل بحيث يمكن اتخاذ قرار الاستثمار في مصنع ثانٍ خلال العام المقبل. وتتكون خطة التمويل من جزأين: تمويل عبر الميزانية العمومية لـSolar Foods، ومساهمات من شركاء استراتيجيين يُفترض أن يتولّوا أجزاءً معيّنة من المنشأة. ومن إطار التمويل عبر الميزانية العمومية البالغ نحو 190 مليون يورو، جرى حتى الآن تأمين نحو 70 في المئة. وتعتزم Solar Foods جمع الجزء المتبقي من مؤسسات مالية خاصة ومقرضين ومستثمرين إضافيين في رأس المال. ولم يُتخذ بعد قرار بشأن التوزيع النهائي.",
        "ومن الشروط الأساسية، ولا سيما بالنسبة إلى المقرضين، توافر تدفقات نقدية حرة كافية لسداد الديون. ويوضح ساورا: «السؤال إذن هو: ما حجم الدين الذي تسمح به الربحية والتدفقات النقدية الحرة؟». ووفقًا له، تغطي خطابات نوايا غير ملزمة من عملاء محتملين بالفعل كامل الطاقة الإنتاجية للمصنع التالي، لكن لا يزال يتعين تحويلها إلى التزامات شراء ملزمة.",
    ],
    cta="أهم أخبار مستقبل الغذاء كل أسبوع: ذا بريف.", cta_btn="اشترك مجانًا", cta_href="../../ar/#signup",
    foot_brand="فيوتشر فود وورلد · ذا بريف", foot_links=[("../../impressum.html", "Impressum"), ("../../datenschutz.html", "سياسة الخصوصية")],
)

def e(s): return html.escape(s, quote=True)

def page(d):
    up = "../../" if d["dir"].count("/") else "../"
    url = f"{BASE}/{d['dir']}/"
    alts = [("en", f"{BASE}/solein-inside/"), ("ko", f"{BASE}/kr/solein-inside/"), ("ar", f"{BASE}/ar/solein-inside/")]
    if d["lang"] == "de": alts.insert(1, ("de", f"{BASE}/de/solein-inside/"))
    alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{h}">' for l, h in alts)
    robots = '  <meta name="robots" content="noindex">\n' if d["robots"] else ""
    nav = "\n".join(f'        <a href="{h}" hreflang="{l}" lang="{l}">{t}</a>' for h, l, t in d["nav"])
    paras = [f'          <p>{e(d["paras"][0])}</p>']
    paras.insert(0, f'          <figure class="portrait"><img src="{up}img/ilkka-saura.jpg" width="600" height="776" alt="{e(d["portrait_alt"])}" loading="lazy"><figcaption>{e(d["portrait_cap"])}</figcaption></figure>')
    for i, p in enumerate(d["paras"][1:], start=1):
        if i in d["heads"]:
            paras.append(f'          <h2>{e(d["heads"][i])}</h2>')
        paras.append(f"          <p>{e(p)}</p>")
    foot = " · ".join(f'<a href="{h}">{t}</a>' for h, t in d["foot_links"])
    return f"""<!DOCTYPE html>
<html lang="{d['lang']}" dir="{d.get('textdir', 'ltr')}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(d['title'])}</title>
  <meta name="description" content="{e(d['desc'])}">
{robots}  <link rel="canonical" href="{url}">
{alt}
  <meta property="og:type" content="article">
  <meta property="og:title" content="{e(d['h1'])}">
  <meta property="og:description" content="{e(d['desc'])}">
  <meta property="og:image" content="{BASE}/img/solein-inside.jpg">
  <link rel="icon" type="image/svg+xml" href="{ICON}">
  <link rel="stylesheet" href="{up}css/landing.css">
  <link rel="stylesheet" href="{up}css/article.css">
</head>
<body>
  <header class="header">
    <div class="container header-inner">
      <a href="{d['home']}"><img class="logo" src="{up}img/FFW-Logo-Anton-Zweifarbiges-Blatt.png" width="2167" height="289" alt="FutureFoodWorld"></a>
      <nav class="lang" aria-label="{e(d['nav_label'])}">
{nav}
      </nav>
    </div>
  </header>

  <main>
    <article class="article">
      <div class="container">
        <p class="eyebrow">{e(d['eyebrow'])}</p>
        <h1>{e(d['h1'])}</h1>
        <p class="lead">{e(d['lead'])}</p>
        <p class="byline">{e(d['byline'])}</p>
        <figure class="hero-figure"><img src="{up}img/solein-inside.jpg" width="1600" height="900" alt="{e(d['hero_alt'])}"><figcaption>{e(d['hero_cap'])}</figcaption></figure>
        <div class="body">
          <p>{e(d['first'])}</p>
          <p id="weiterlesen">{e(d['cont'])}</p>
{chr(10).join(paras)}
        </div>
        <div class="cta">
          <p>{e(d['cta'])}</p>
          <a class="btn" href="{d['cta_href']}">{e(d['cta_btn'])}</a>
        </div>
      </div>
    </article>
  </main>

  <footer>
    <div class="container">
      <span>{e(d['foot_brand'])}</span>
      <span>{foot}</span>
      <p class="copyright">© löffel.media</p>
    </div>
  </footer>
</body>
</html>
"""

for d in (DE, EN, KR, AR):
    p = ROOT / d["dir"] / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(page(d), encoding="utf-8")
    print("wrote", p.relative_to(ROOT))
