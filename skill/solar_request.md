# Solar Pro4 영문 보고서 새로 작성

Solar Pro4가 매 단계에서 영문 원고 전체를 작성한다. 첨부한 고정 근거 요약과 포함된 skill을 사용한다. 초안 단계의 입력은 고정 근거와 이 요청서다. 최종 단계에는 별도 최종 요청서와 이번 실행의 초안·진단이 추가되고, 초안은 검토 대상이다. 이전 실행의 원고·응답·대화와 외부 검색 결과를 사용하지 않는다. 첨부 파일을 읽는 도구만 사용할 수 있다. Markdown 코드 울타리 없이 아래 NEW CONTENT JSON만 반환한다.

간결한 학술 영어로 작성한다. 연구 질문은 약물 상호작용에 따른 이상반응 예방이다. 사실마다 출처·연구 집단·평가변수·단위·불확실성을 보존하고, 기존 관찰과 이번 분석 및 미검증 가설을 구분한다. 장식용 표지를 넣지 않는다. 분량은 첨부한 `style_and_length_brief.md`의 상한표를 지킨다. 초록 150단어 이하, 본문 여섯 절 합계 2,000단어 이하, 한 절 380단어 이하, 그림 캡션 각 90단어 이하다. 이는 채워야 할 목표가 아니라 넘으면 안 되는 상한이며, 같은 사실이 표·그림에 있으면 본문에서 뺀다. 한 문장은 40단어를 넘지 않고 세미콜론으로 독립절을 잇지 않는다. 제목은 핵심 연구 질문을 드러낸다. 표와 그림의 값을 본문에서 모두 반복하지 않는다. 분량을 줄이더라도 과학적 해석에 필요한 한계는 유지한다. 첨부한 문체 지침의 금지 항목도 그대로 적용한다.

작성 지시와 출판할 본문을 구분한다. 이 요청의 편집·배치·인용 지시를 본문, 표 셀·주석, 그림 캡션으로 번역하거나 설명하지 않는다. 결과의 표현 방식이나 수치를 꾸며내지 않았다는 설명 대신, 실제 관찰 결과와 원천에서 제공한 범위를 직접 서술한다. 보고서에는 연구 내용과 실제 재현 방법을 담는다.

그림 캡션은 그림의 분석적 메시지로 시작한다. 그림 3과 5의 결과별 출처는 digest의 `figure_endpoint_ownership`에서 실제 그림 경로에 연결된 항목을 확인한다. 같은 그림에 두 연구가 포함된다는 사실과 하나의 결과가 두 연구에서 산출됐다는 주장은 구분한다. 번호 없이 작성하면 코드가 맞는 번호를 붙인다. 정확한 `Figure N`으로 시작하는 완전한 문장이나 제목도 허용하며, 이때 코드가 번호를 한 번만 표시하고 문장과 구두점을 그대로 보존한다. 표 제목과 번호는 코드가 표시한다.

자료에서 not reported, not established, 빈칸으로 표시된 항목은 보고 여부의 한계다. 이를 실제로 측정하지 않음, 시행하지 않음, 없었음으로 바꾸지 않는다. 연구 설계·배정 순서·유전형·임상 결과에도 같은 원칙을 적용한다.

각 결과는 표·그림·본문 중 가장 알맞은 위치에서 한 번 충분히 설명한다. 본문은 해석, 표는 수치·설계, 캡션은 그림 읽는 법과 해당 그림의 핵심 한계에 집중한다. 인용 번호를 어디에 배치했는지에 대한 설명은 출판할 내용이 아니다. 검토해야 할 사실 목록을 모두 문장으로 나열할 필요는 없다. 아래에서 표에 배정한 사실은 표에만 쓰고 본문은 연결·해석을 담당한다.

절마다 아래에 적힌 '내용'을 담되 문장 수는 그 내용을 전달하는 데 필요한 만큼만 쓴다. 어느 절도 380단어를 넘지 않고 여섯 절 합계는 2,000단어를 넘지 않는다. 상한을 채우려고 설명을 늘리지 않는다. 6절은 종합 한 문단과 설계 설명 세 문장을 작성하며, 설계 설명 세 문장의 합계는 코드가 85단어 이하로 검사한다. 아래 사실 목록은 선택·대조용 자료이며 전부 문장으로 옮기는 목록이 아니다. 같은 주장과 결론의 반복, 그림에 이미 보이는 유전자·수치의 나열을 덜어내고 필수 한계는 해당 주장을 제시하는 위치에 남긴다. JSON 반환 전에 `style_and_length_brief.md`의 분량·문체 항목을 다시 점검한다.

초록에서 반드시 연결할 두 분석 결과는 AC50을 허용한 대안에서 생긴 개별 약물 공유 assay 맥락 한 개와 두 fluvoxamine 조합의 스크리닝 표적 겹침 감소가 **같은 원출처**에 의존한다는 점이다. 개수의 범위는 AC50 대안이다. 품질 표지를 허용한 별도 대안에도 다른 진단용 맥락 한 개가 있다. 두 대안을 모두 쓰면 겹침 감소의 출처를 AC50 연구(PMID 37468498)로 명시한다. 방금 언급한 품질 표지 연구를 가리킬 수 있는 대명사나 모호한 지시어를 피한다. 초록에서는 보조 alprazolam 연구 둘을 소개하는 대신 이 핵심 분석 연결과 제한된 결론을 담는다.

아래 절별 근거 설명은 정확성을 확인하는 기준이며 그대로 옮길 완성 문안이 아니다. 초록은 150단어를 넘지 않는다. 연구 질문 → 실제 자료 연결·필터·출처 제외 방법 → 핵심 관찰과 계산 결과 → 이 분석이 연구 질문에 준 답 순서로 구성한다. 필터 조건과 식별자를 괄호 안에 나열하지 않는다. 그 상세는 그림 2와 표에 있다. 초록에는 E01의 실제 관찰 수치를 포함한다. 겉보기 경구 청소율 0.40 → 0.14 mL/min/kg, 반감기 51 → 118시간이며 둘 다 p<0.01이다 [1]. 이 수치는 해당 연구가 보고한 결과로 인용한다. 분석 결과로는 820개 ChEMBL 기록에서 엄격한 기준의 50개가 남았으나 조건이 맞는 개별 약물의 공유 assay 맥락은 0개이고, AC50 대안의 유일한 비교 맥락과 표적 겹침이 같은 출처에 의존한다는 발견을 적는다. 0개를 병용시험 부재나 생물학적 상호작용 부재로 바꾸지 않는다. 초록은 기전 가설로 끝낸다. diazepam의 산화대사와 lorazepam의 글루쿠론산화가 다르고 fluvoxamine이 산화효소를 억제하므로 두 조합의 위해가 다를 수 있다는 검증 가능한 가설이 이 분석의 답이다. 이것이 임상 위해의 증명이 아니라는 범위 구분은 한 구절로 유지하되, 초록을 한계 서술로 끝내지 않는다. 초록의 필터·출처 제외 계산은 이 프로젝트의 결과로 서술하고, 사람 PK 관찰은 해당 연구 [1,15]가 보고한 결과로 인용한다. ChEMBL 수집 출처는 [17]이다. 자세한 14일 설계는 6절에 둔다. 전체 후보·유전자 목록, 모든 대안 필터 수치와 임상 연구별 인원·측정값은 초록에서 나열하지 않는다.

초록의 방법은 실제 식별자 연결, 엄격한 assay 적격성 검사, 출처별 제외 분석을 짧게 설명한다. 개별 필터 조건은 검증된 `facts.strict_filter`에서 그림 2에 표시하므로 초록에 나열하지 않는다. 초록은 50/820·공유 맥락 0개와 AC50 맥락의 출처 의존성을 독립적으로 이해할 수 있게 쓴다. 결론은 계산으로 확인한 내용이 후보 선정·후속 검증에 어떤 의미인지 답한다. CYP3A4의 수집 근거는 약리학적 억제다.

유전형 보고 범위는 `genotype_reporting_scope`에서 확인한다. E01·E03·E17의 `not_reported`와 `whole_study_genotype_measurement=unknown`은 검토한 초록·라벨의 보고 한계다. 실제 연구에서 유전형을 측정하지 않았다는 사실이 아니다. E16은 유전형 측정이 확인된 별도 연구다.

초록은 질문·방법·결과·의미를 요약하고 1절은 후보 선정의 이유를 전개한다. 초록의 연속 문장을 1절 첫 문단에 복사하지 않는다. 동일한 식별자·핵심 사실을 필요한 곳에 재사용할 수 있지만, 본문은 해당 절에 필요한 새로운 연결과 해석을 제공한다.

초록은 핵심 두 조합의 연구 질문, 실제 ID 연결·assay 비교·출처 제외 방법, 이번 계산 결과와 제한된 결론을 전달한다. 데이터베이스 아홉 곳의 전체 이름과 엄격 필터의 모든 술어는 각각 표 2와 그림 2에 둔다. Alprazolam 확장의 연구별 표본·평가변수 설명은 5절과 표 3에 배치한다. 초록이 이 상세 설명을 다시 수행할 필요는 없다.

모든 위치의 관찰 설명에는 같은 출처 범위를 적용한다. E16은 한 외래환자 표본에서 유전형과 PK를 함께 측정했다. E17은 별도 건강인 표본에서 PK와 정신운동을 함께 측정했다. 두 연구에 모두 PK가 있으므로 유전형과 PK 자체가 서로 다른 표본에서 왔다고 쓰지 않는다. 표 3은 E01의 원래 평균을, 그림 3은 그 평균에서 계산한 두 비율을 표시한다. 그림의 표시 값을 평균이라고 부르지 않는다.

PubChem 연결 역할은 `pubchem_form_scope`의 실제 추출 범위에 근거한다. INCB 기준 물질 여섯 개는 각각 한 형태의 CID·전체 InChIKey를 대조했다. 두 형태를 수집한 대상은 외부 상대약 fluvoxamine이며 유리형 CID 5324346과 maleate CID 9560989를 구별했다. 이 관찰은 다른 염 형태가 존재하지 않는다는 뜻이 아니다.

## Source and citation discipline

문단·표·캡션의 `citation_ids`에는 `citation_registry`의 문자열 ID를 최소 8종 사용한다. 코드가 번호와 원본 서지정보를 처리한다. 연구별 표 셀에 해당 ID를 넣을 수 있다. 본문에 없는 관련 논문을 덧붙이거나 PMID에서 인용 번호를 유추하지 않는다. 각 인용은 인접한 주장을 직접 지지해야 한다. JSON 예시의 인용 목록은 해당 절의 가능한 출처다. 실제로 설명하지 않은 출처는 문단의 citation_ids에서 제외하고, 여러 주제가 있는 문단은 각 주장에 맞는 번호를 그 문장에 붙인다.

참고문헌 번호는 `citation_registry`의 ID를 코드가 정렬해 표시하므로, 실제로 인용한 ID만 목록에 나온다. 인용하지 않은 ID가 중간에 있으면 최종 목록의 번호가 끊긴다. registry의 모든 항목을 쓸 필요는 없지만, 주장을 실제로 뒷받침하는 항목을 빠뜨려 번호가 비지 않게 한다. 특히 CYP2C19 CPIC 지침 [8]과 고용량 benzodiazepine의 GABA-A 조절 [9]은 반드시 인용한다. 두 항목은 각각 CYP2C19 유전형 해석과 benzodiazepine 약리의 근거다. 5절에서 CYP2C19 유전형을 다루는 문장에 [8]을 인용한다. 그리고 benzodiazepine의 반응이 GABA-A 수용체 아형과 실험 농도 조건에 따라 달라진다는 문장을 5절이나 6절에 한 문장으로 넣고 [9]를 인용한다. 이 문장은 두 조합의 약리 차이를 설명하는 데 필요하므로 분량을 줄일 때도 남긴다. 그 밖에는 근거가 없는 자리에 번호를 채우기 위한 인용을 붙이지 않는다.

`citation_ids: []`는 프로젝트의 선정 판단·계산·미검증 설계·실행 및 저자성에 사용할 수 있다. 프로젝트 데이터의 집계와 실행 명령에 임상 연구 인용을 붙이지 않는다. 공식 DB 문서는 검색 방법과 해당 데이터 해석을 뒷받침한다. 이번 추출의 건수는 로컬 집계가 근거다.

아래 JSON은 절별 문단과 출처 ID가 있는 작성 틀이다. 연구 본문, 그림 캡션 다섯 개, 표의 연결·관찰·해석 문구를 새로 작성한다. 각 본문 문단에서 해석한 출처의 인용을 유지한다. 특히 1절 둘째 문단은 세 추가 후보를 비교하는 다섯 출처 [3,12,14,13,7]을 연결한다. 6절의 종합 문단은 기존 근거와 미검증 관찰 설계를 구분한다. 문장에 직접 붙인 유효 인용 번호는 조판 시 그대로 보존된다.

The core claim-source map is:
- Diazepam/fluvoxamine human PK E01 -> [1]. E02 label retells E01 -> [15]; one underlying study.
- 병용 비교 연구 E03 → [15], DailyMed의 fluvoxamine maleate tablets 제품 라벨 §7.2. 연구의 비교 약물은 lorazepam이다.
- Alprazolam/fluvoxamine healthy volunteers E17 -> [2]; psychiatric-outpatient genotype/PK E16 -> [5].
- Diazepam/diltiazem study E05 [4] genotyped CYP2C19 and tested pharmacological CYP3A4 inhibition by diltiazem. E04 [6] examined lorazepam UGT2B15 genotype and clearance with valproate or rifampin.
- Fluvoxamine CYP2D6 CPIC synthesis E06 -> [10]; ex vivo CYP2C19 probe E07 -> [11]. Their endpoints are drug metabolism and guideline-supported pharmacogenetic interpretation.
- Methadone confounded case E09 -> [3]; methadone CYP2B6 guideline E10 -> [12]. Codeine candidate's broader opioid cohort E08 -> [14]; methylphenidate/SSRI cohort E11 -> [13], separate methylphenidate CES1 study E12 -> [7]. Fluvoxamine CPIC guidance -> [10]. 이 목록은 주장과 출처의 대응표다. 실제로 설명한 주장에 해당 출처만 배정하며, CPIC 지침을 제품 라벨 [15]만으로 인용하지 않는다.
- Identity/assay/protein/pathway database records -> [16]/[17]/[18]/[19]; OCD associations -> [20]; ClinPGx -> [21]; CPIC pair records -> [22]; supplied Green/Yellow lists -> [23]/[24]. OCD indication -> [15].
- PubMed metadata were retrieved by PMID through NCBI EFetch -> [25]. This documents the retrieval method, not the project's selected corpus size. Individual clinical claims still cite their own publications.
- 3절·그림 2의 분석 출처: ChEMBL [17]. PMID 37468498과 8978853은 원연구 식별자이며 독립 registry 항목은 없다.

## Section 1: question, selection, identity

선정 출처를 별개의 주어로 구분한다. 수업 대조표에서 목록 물질 여섯 개를 선정했다. 여섯 개를 언급할 때는 표 1이 그중 benzodiazepine 세 개(diazepam, lorazepam, alprazolam)의 신원 정보만 싣는다는 점을 같은 문장이나 바로 다음 문장에서 밝힌다. 나머지 세 개(codeine, methadone, methylphenidate)는 1절 둘째 문단에서 선정 판단으로 다룬다. 본문이 "여섯"이라고 하는데 표 1에 세 행만 보이는 상태로 두지 않는다. 외부 상대약 fluvoxamine의 신원은 PubChem에서 별도로 수집했으며 대조표에 대응 행이 없다. 전체 프로젝트의 일곱 물질을 모두 대조표에서 얻었다고 서술하지 않는다. 표 1의 정확한 주석과 별개로, 본문에서 주장하는 각 출처도 일치해야 한다.

1절은 세 물질이 어떤 범위에서 선택됐는지 수치로 밝힌다. `class_screen.selection_funnel`의 값을 쓴다. 목록 373행에서 고유 명칭 355개를 얻었고, 그중 320개가 단일 화합물로 PubChem 식별자를 받았으며, 33개는 화합물이 아니어서 식별자가 없다. 그 33개의 내역(통계 보고 항목 25, 계산된 보고 조합 4, 식물 또는 혼합물 3, 독립 검증되지 않은 명칭 1)을 한 문장으로 밝힌다. 이는 조회 실패가 아니라 분류 결과다. 이어서 benzodiazepine 계열 39개를 가려내 32개를 ChEMBL에 연결했고 그중 23개에 활성 기록이 있었으며, 사람 약동학 근거가 맞물리는 세 개를 핵심 비교 대상으로 삼았다고 쓴다. 선택이 자료 가용성에 따른 것이지 그 세 개가 계열에서 특별해서가 아니라는 점을 밝힌다. 연결되지 않은 7개는 최근 지정된 신종 benzodiazepine이며, ChEMBL 등재명이 없다는 사실이 물질의 부재를 뜻하지 않는다고 덧붙인다. 이 수치들은 표가 아니라 본문 한 문단으로 서술한다.

1절에서 임상 근거를 선정 이유로 설명하는 문단에는 그 근거의 인용을 붙인다. Diazepam/fluvoxamine 직접 사람 PK는 E01 [1], lorazepam/fluvoxamine 임상 비교는 E03 [15], alprazolam/fluvoxamine 유전형·외래환자 PK는 E16 [5], 건강인 정신운동 관찰은 E17 [2]다. E16만 설명한 문단에 E17 인용을 추가할 필요는 없다. 식별자 출처 [16,23,24]는 물질 신원을 뒷받침하며 임상 관찰의 출처를 대신하지 않는다.

이 절은 두 문단으로 작성한다. 선정 기준과 세 사례의 연구 역할을 설명하고, 아래 세 추가 후보의 근거를 비교한다. 선정 기준은 INCB/PubChem 목록·구조 신원, 직접 사람 병용 관찰, 비교·반대 근거, 정신과·개인차 관련성, 출처 간 연결과 작은 추출본의 재현 가능성이다. ChEMBL 수집 대상은 diazepam, lorazepam, 외부 파트너 fluvoxamine이다. Diazepam/fluvoxamine [1]은 직접 사람 PK, lorazepam/fluvoxamine [15]은 별도 연구에서 기술한 같은 파트너 비교, alprazolam/fluvoxamine [5,2]은 유전형과 환자 PK 근거 및 별도의 건강인 관찰을 제공한다. 이 세 역할이 왜 후속 연구에 적합한지 근거 자체를 설명한다. 전체 목록 범위·ID·조회일은 표 1과 주석에 둔다.

The included diazepam-fluvoxamine and lorazepam-fluvoxamine observations come from separate studies. Their within-study comparisons are retained. They provide no head-to-head estimate comparing the diazepam-fluvoxamine regimen against the lorazepam-fluvoxamine regimen.

Diazepam oxidative metabolism differs from lorazepam glucuronidation. Fluvoxamine inhibition evidence and this difference motivate a clinical-outcome hypothesis.

둘째 문단에 사용할 후보별 근거:

| 후보 | 실제 근거와 출처 | 선정 판단의 이유 |
| --- | --- | --- |
| methadone | E09 case [3]: fluvoxamine added to stable methadone and diazepam; background therapies changed after admission. E10 CYP2B6 guideline [12]. | Deferred: confounded two-drug attribution and limited PGx actionability. |
| codeine | E08 four-opioid cohort, reduced-metabolism phenotype integrating CYP2D6 genotype and inhibitor information, pain-related emergency visits [14]. | 방향이 다른 대조 사례로 유지. 보고된 결과는 여러 opioid의 통증 관련 응급방문이며 codeine만의 CNS 독성이나 활성화의 직접 측정값은 아님. |
| methylphenidate | E11 psychiatric claims cohort with SSRI coadministration [13], no significant overall adverse-event increase; E12 CES1 study [7], separate healthy participants. | Scope comparison; class-level cohort and disjoint genotype sample. |

표 1 출력 필드: 5열 (substance, IDS, schedule, original PDF page, CID), 3행 (diazepam PD 006/IV/10/3016; lorazepam PL 004/IV/11/3958; alprazolam PA 004/IV/10/2118), citation_ids=["16","23","24"]. 주석에는 조회일 2026-11-30 UTC, Yellow List: 197 rows, Green List: 176 rows, 총 373개 목록 행 중 선정한 6개 목록 물질을 적는다. 외부 파트너 fluvoxamine의 PubChem CID는 5324346이며 수업 대조표에 대응하는 INCB 행이 없다. 목록 행 수와 고유 화합물 수, 염과 유리형을 각각 구분한다.

## Section 2: what was extracted and how it was linked

이 절은 한 문단의 본문과 표 2, 그림 1의 캡션으로 구성한다. 본문은 두 구체적 연결 예와 식별자 대조 결과에 집중한다. 첫 예는 PD 006 → CID 3016 → CHEMBL12 및 별도의 C01/E05 → CYP2C19/P33261 → Reactome 연결이다. 둘째 예는 아래 UniProt → Ensembl → 질환 ID다. C02–C05의 관계를 본문에서 다시 열거하지 않고 그림 1의 해당 패널과 캡션에 둔다. 다른 출처의 관계를 설명하면 그 관계의 실제 출처가 필요하다. 출처별 건수·범위·역할은 표 2에만 모은다. 표의 세 열은 source, extracted information, connection/use다. 표는 대조표 1행과 온라인 출처 아홉 곳의 9행을 합쳐 10행으로 작성하고, Green/Yellow 대조표 행에 [23,24]를 인용한다. 실제 coverage 표를 따른다.

표 2의 각 행에는 `source`, 실제 ID 연결 또는 분석 역할을 설명하는 짧은 영문 `connection`, `citation_ids`를 쓴다. 집계값과 형태별 자료 건수는 검증된 결과에서 자동 표시된다. `note`는 빈 문자열이다.

| 출처 | 실제 연결·사용 역할 | 인용 ID |
| --- | --- | --- |
| Classroom crosswalk | IDS·schedule·PDF 페이지로 출발 목록 행 추적 | 23,24 |
| PubChem | CID·InChIKey로 물질 신원과 화학적 형태 대조 | 16 |
| ChEMBL | 분자·모체 ID로 assay·표적·문헌에 연결하여 비교 적격성과 출처 의존성 분석 | 17 |
| UniProt | accession과 Ensembl 안정 ID로 단백질·유전자 기록 연결 | 18 |
| Reactome | UniProt accession으로 문서화된 경로 소속 확인 | 19 |
| Open Targets | Ensembl 안정 ID와 MONDO 질환 ID로 근거와 별도 조회 점수 연결 | 20 |
| ClinPGx | 약물–유전자 주석과 근거 수준으로 개인차 자료 범위 확인 | 21 |
| CPIC | 기록된 약물–유전자 쌍, 근거 수준, 연결된 가이드라인이 있는 경우 그 출처 확인 | 22 |
| PubMed | PMID와 EFetch로 원저·가이드라인의 신원 및 반복 출처 추적 | 25 |
| DailyMed | 제품 라벨의 상호작용 절로 별도 비교 관찰과 기존 연구 재인용 구별 | 15 |

Alprazolam 확장은 INCB/PubChem과 문헌 근거를 사용한다. 그림 1A는 diazepam과 lorazepam의 신원 연결을 보여준다.

본문은 다음 구체적인 연결 예와 그 의미에 집중하고 출처별 개수는 표 2에서 제시한다. Classroom PD 006 -> PubChem CID 3016 -> CHEMBL12; separately LITERATURE-CURATED C01/E05 -> CYP2C19/P33261 -> Reactome R-HSA-211981 [4,16,17,18,19,23]. PubChem 신원 확인은 INCB 후보를 대상으로 했다. ChEMBL을 이용한 분자·assay 연결은 그중 diazepam과 lorazepam, 그리고 별도 파트너 fluvoxamine에 한정한다. Alprazolam과 다른 INCB 후보까지 ChEMBL에 연결한 것으로 서술하지 않는다. ChEMBL did NOT establish C01/C02's CYP metabolism relations. E05 used diltiazem; exact fluvoxamine PK is E01 [1]. Reactome supplied documented pathway membership; this project did not measure pathway activity. InChIKeys belong to the classroom crosswalk/PubChem, not the official INCB PDF.

단백질–질환 연결은 안정 ID로 대조한 실제 사례와 반환 상태를 설명한다 [18,20]. CYP2C19 / UniProt P33261 → Ensembl ENSG00000165841 → Open Targets MONDO_0008114가 한 예다. 원래 UniProt 교차참조를 보존하고 ENSG 식별자의 끝 버전 접미사만 제거해 안정 ID를 대조했다. CYP2D6의 복수 교차참조를 포함해 단백질 11개에서 안정 ID 12개를 조회했고, 11개가 일치하고 1개에는 연관이 반환되지 않았다. ID 일치는 기록의 신원 연결을 보여준다.

그림 1의 패널별 사실: A는 신원 연결. B는 정확히 다섯 화학물질–유전자 행: C01 diazepam→CYP2C19 대사 [4], C02 diazepam→CYP3A4 대사 [4], C03 fluvoxamine→CYP2C19 ex vivo probe 억제 [11], C04 fluvoxamine→CYP3A4 라벨 억제 주석 [15], C05 lorazepam→UGT2B15 유전자형·청소율 연관 [6]. C01/C02 partner=diltiazem, C05 partner=valproate/rifampin. B에는 별도의 CYP2C19 Reactome 소속 관계가 있다. C는 연구 출처 관계: E02가 E01 재인용 [1,15], E03은 별도 연구. 캡션 필드: 패널 기능·핵심 근거 유형; citation_ids=["4","11","6","1","15"] 및 설명한 신원·경로의 출처.

## Section 3: assay eligibility and source dependence

이 절은 한 문단으로 구성한다. 약물별 적격 기록 부재와 공유 맥락 불일치, AC50 맥락과 출처 제외 결과가 연결되는 이유를 해석한다. 맥락 수와 구성원은 `profile_context_counts`, `shared_context_members` 표로 확인하며, 약물별 행 수로 구성원을 추측하지 않는다. 완전한 필터와 상세 수치는 그림 2에 표시된다.

그림 2가 이미 보여주는 필터 프로파일별 수치를 본문에서 다시 나열하지 않는다. 본문은 세 프로파일이 대안 관계라는 점과 출처 의존성의 의미만 설명한다. 문단의 마지막 판단은 이 출처 의존성이 후보 해석에 주는 의미를 한 번 설명한다. 아래 사실 목록 전체를 본문에서 열거할 필요는 없다.

이 절에 계열 스크리닝 문단을 하나 더 둔다. `class_screen`의 값을 쓰며, 세 물질 추출본의 수치와 섞지 않는다. 두 분석은 서로 다른 자료 범위를 가지므로 각 수치가 어느 쪽인지 문장에서 구분되어야 한다. 세 물질 추출본은 820개 기록이고, 계열 스크리닝은 benzodiazepine 23종과 fluvoxamine을 합쳐 3,564개 기록과 236개 사람 표적이다.

이 문단이 답해야 할 질문은 두 조합이 같은 표적에 함께 작용해 독성이 더해질 가능성이 있는가다. 다음 순서로 쓴다. 먼저 세 물질만으로는 이 질문에 답할 수 없는 이유를 한 문장으로 말한다. 표적 중첩이 하나의 스크리닝 문서에서 나올 수 있고, 실제로 짝 분석의 중첩이 단일 2023년 문서에 의존했기 때문이다. 다음에 계열 수준에서 두 집단이 갈린다는 관찰을 쓴다. 계열은 GABA-A 수용체 표적 18개를 갖고 그중 fluvoxamine과 공유되는 것은 없으며, 23종 중 11종이 GABA-A 표적을 갖는다. 공유되는 83개 표적의 구성은 cytochrome P450 5개와 세로토닌 수용체·수송체 6개다. 마지막으로 이 관찰이 무엇을 지지하는지 한 문장으로 쓴다. 공유 지점이 수용체가 아니라 대사 효소라는 사실은 약동학적 상호작용 해석과 일치하며, 수용체를 공유해 작용이 더해지는 약력학적 상승작용의 근거는 이 추출본에 없다.

계열 스크리닝 문단 뒤에 상호작용 네트워크를 두 문장으로 덧붙인다. `screening_breadth`의 값을 쓴다. 스크리닝된 단백질 사이의 보고된 기능적 연관을 조회한 결과, GABA-A 아단위는 서로 조밀하게 연결돼 있으나(166개) GABA-A와 CYP 효소 사이의 연관은 0개다. 앞 문단이 두 약물군이 GABA-A 표적을 공유하지 않는다는 것을 보였다면, 이 결과는 두 단백질 족이 연결조차 되어 있지 않다는 것을 더한다. 따라서 이 자료에서는 수용체 경로가 지지되지 않고 대사 경로만 남는다. 네트워크 점수는 문헌 채굴을 포함한 연관 근거이며 측정된 결합이 아니라는 단서를 한 번 붙인다.

PubChem BioAssay 수치는 2절의 출처 표나 1절의 선별 문단에서 조회 범위를 말할 때 쓸 수 있다. 화합물 34종에서 어세이 기록 25,318건과 고유 어세이 4,833건을 받았고 결과는 비활성 12,007, 활성 2,985, 미결정 2,014, 미지정 8,312로 기록돼 있다. 이 수치는 시험된 범위이지 효력이나 안전성이 아니며, 비활성 판정은 해당 어세이의 조건에서만 성립한다. 숫자를 본문에 늘어놓지 말고 조회 범위를 말하는 한 문장에 담는다.

이 문단의 수치는 조회된 범위를 뜻한다는 점을 한 번만 덧붙인다. 공유 표적은 두 약물이 같은 표적에 대해 측정됐다는 뜻이지 결합 강도가 비슷하다는 뜻이 아니고, 어떤 표적 족이 fluvoxamine 쪽에 없다는 것이 그 활성의 부재를 뜻하지 않는다. 이 단서를 절의 다른 문단에서 되풀이하지 않는다.

- 820 is a coverage count of human-target binding/functional records with mixed activity statuses. It is not an active-hit count or a participant/trial count. Active annotations do exist in these records; never imply that all 820 are inactive.
- Strict filter: Ki/Kd/IC50/EC50, relation exactly '=', positive values expressed in nM, blank or Manually validated validity status, and potential duplicates excluded. The rule accepts either validity status. All 50 retained records in this extract have blank validity status. There are ZERO comparable individually-tested shared assay contexts. The complete checked predicate appears in Figure 2.
- Different data gaps: strict retention is 43/397 diazepam, 0/276 lorazepam and 7/147 fluvoxamine records. Lorazepam has no individually eligible record in this extract; diazepam and fluvoxamine have eligible records but no fully aligned shared context under these filters. Neither absence is evidence of no biological interaction. Figure 2A displays eligible counts. The drug-specific denominators are in the source-form coverage data. Table 2 displays the combined ChEMBL total.
- Adding AC50: 64 records, ONE shared context CHEMBL5291853/PMID37468498. Members are ONLY diazepam and fluvoxamine. Lorazepam's one AC50-eligible record is not a member of that context.
- Allowing quality-flagged quantitative values diagnostically: 57 records, ONE DIFFERENT context CHEMBL650074/PMID8978853, members diazepam and lorazepam. This is not an inequality/range-relations filter. Profiles are alternatives, not sequential steps.

두 대안을 함께 요약할 때는 각각의 `study_key`를 구분한다. AC50 맥락과 공유 표적 겹침 감소의 공통 출처는 PMID 37468498이다. 품질 표지 대안의 맥락은 별도 연구인 PMID 8978853에서 왔다.
- This analysis groups records of compounds tested individually by assay, target, endpoint, unit and source. Its zero-context result measures the availability of aligned individual-compound measurements under the strict filter. Combination-trial evidence comes from the separate literature and label review in Section 4.
- Source-group removal operates within the ChEMBL extract of all 820 screened activity records, including inactive records. One study/document group is removed at a time, using its PMID, DOI or ChEMBL document key. The outcome is the number of shared screened target IDs for each drug pair. This is distinct from integrating nine online data sources. Removing PMID 37468498 lowers the two fluvoxamine-pair target overlaps from 61 to 14 and from 59 to 12; that study also supplies the AC50-profile context. Strict assay alignment and this coverage analysis use different eligibility rules.

정량 비교 가능성, 전체 스크리닝 집합의 출처 의존성, 대사 기전과 직접 사람 병용 관찰이 각각 후보 판단에 어떤 정보를 제공하는지 설명한다.

Figure 2 has TOP panel A and BOTTOM panel B. A shows per-drug counts and separate PROFILE-level context counts. B displays all 127 pair-specific source-group removals, with selected minima. Diazepam/lorazepam is only a coverage reference. 해당 절·캡션의 citation_ids에는 "17"을 사용한다. 캡션은 패널 읽는 법과 커버리지·위험의 구분에 집중하고 본문에 이미 쓴 필터별 결과 숫자를 반복하지 않는다.

## Section 4: direct human observations

E03 [15]의 출처 제품은 fluvoxamine maleate tablets이고, 해당 위치는 DailyMed 라벨 §7.2의 lorazepam 항목이다. 제품명과 연구의 비교 약물을 구분해 표현한다. E03을 초록·본문·표·캡션에서 라벨 출처로 설명할 때 제품명을 쓰려면 이 fluvoxamine 제품명을 사용한다.

임상 위해 발생률이나 상승독성 추정의 가용성을 말할 때 주어는 E01 초록, E03 라벨 기술 또는 이번에 수집한 근거로 한정한다. 두 연구 전체를 주어로 삼아 그 지표를 측정·평가·추정하지 않았다고 단정하지 않는다. 수집한 발췌본으로는 시행 여부를 알 수 없다.

이 절에 이상반응 보고 문단을 하나 더 둔다. `adverse_event_screen`의 값을 쓴다. 이 층은 연구 프로토콜 밖에서 두 약을 함께 복용한 환자를 관찰하는 유일한 자료이므로, 앞 문단들의 연구 근거와 성격이 다르다는 점을 먼저 구분한다. 자발 보고 체계라는 사실을 그 자리에서 밝힌다.

다음을 쓴다. 계열 32종 중 27종이 fluvoxamine과 함께 보고됐고, 핵심 세 조합에서 각각 426건, 670건, 360건의 보고를 받았다. 보고된 이상반응의 구성이 두 핵심 조합 사이에서 종류부터 다르다. diazepam 조합은 약물 상호작용, 저혈압, creatine kinase·transaminase·troponin 상승, 세로토닌 증후군, 독성 뇌병증이 상위를 차지해 전신 독성 소견에 가깝다. lorazepam 조합은 약효 없음, 자살 시도, 상태 악화, 자살 관념이 상위를 차지해 정신과적 경과를 기술한다. 중증으로 분류된 비율과 보고된 전환점(입원·사망 등)도 함께 제시할 수 있다.

해석은 반드시 다음 범위로 제한한다. 이 대비는 대사 가설과 같은 방향이지만 가설을 검증한 것이 아니라 가설과 모순되지 않는 관찰이다. 보고 건수로 두 조합의 위험을 비교하거나 순위를 매기지 않는다. 어떤 수치도 발생률·위험도·확률로 바꾸지 않는다. 보고된 사건을 조합이 일으킨 결과라고 쓰지 않는다. 두 조합은 보고된 적응증과 환자 구성이 다르며, 특히 lorazepam 조합의 상위 용어는 애초에 다른 환자군을 가리킬 수 있다는 점을 한 문장으로 밝힌다. 이 자료의 인용은 openFDA 등재 항목을 쓴다.

이상반응 문단 바로 뒤에 비교 문단을 둔다. `adverse_event_comparison`의 값을 쓴다. 앞 문단의 건수만으로는 아무것도 말할 수 없다는 점을 먼저 한 문장으로 밝힌다. 어떤 이상반응이 조합 보고에서 흔하더라도 그 벤조디아제핀 단독 보고에서도 똑같이 흔할 수 있기 때문이다. 그래서 같은 약을 쓰되 fluvoxamine이 함께 적히지 않은 보고를 배경군으로 받아 비교했다고 쓴다.

각 조합에서 차이가 가장 큰 용어를 두세 개만 들고, **두 비율을 모두 제시한다.** 조합에서 몇 퍼센트, 배경에서 몇 퍼센트라고 쓴다. 한쪽 숫자만 쓰면 비교가 사라지므로 반드시 둘 다 쓴다. 두 조합이 정도가 아니라 종류에서 갈린다는 점을 이 비교로 다시 확인한다.

배경군은 표본이라는 점을 한 문장으로 밝힌다. 전체 모집단 집계에는 별도 인증이 필요해 쓰지 않았고, 대신 연도별로 나누어 표본을 뽑아 보고 관행의 시기 변화가 한쪽으로 쏠리지 않게 했다고 쓴다. 다음은 쓰지 않는다. 비율을 위험도·발생률·확률로 바꾸지 않는다. 두 조합의 위험을 비교하거나 순위를 매기지 않는다. 차이를 측정된 효과라고 쓰지 않는다. 표본이므로 작은 차이를 발견이라고 쓰지 않는다.

2절은 **조회 규모를 밝히는 문장으로 시작한다.** 이 보고서가 선 자료의 크기를 독자가 알 수 있어야 하기 때문이다. `retrieval_scale`의 값을 쓴다. 공개 자원 몇 곳을 조회했고, 응답을 몇 건 보관했으며, 정리된 표 몇 개에 모두 몇 행이 들어 있는지를 한 문장에 담는다. 바로 다음 문장에서 그중 분석의 핵심 주장이 실제로 선 범위가 어디까지인지 구분해 적는다. 모은 양과 주장이 쓰는 양은 다르며, 큰 쪽을 근거로 내세우지 않는다는 점이 드러나야 한다.

`evidence_depth`의 수치는 2절에서 조회 범위를 말할 때 한 문장으로만 쓴다. 분석이 쓴 사람 표적 기록이 전체 활성 기록 중 얼마인지를 밝히는 용도이며, 새 결과가 아니라 범위에 대한 진술이다. 승인 라벨과 임상시험 등록은 이미 기록된 입장이지 이 프로젝트가 측정한 것이 아니라는 점을 덧붙인다. 본문에 수치를 늘어놓지 않는다.

**임상시험 등록은 반드시 한 번 쓴다.** 직전 실행이 이 자료를 통째로 빠뜨렸다. 6절의 다음 질문을 제시하는 자리가 적절하다. 등록된 연구가 몇 건이고 그중 fluvoxamine을 중재로 명시한 것이 몇 건인지 밝히고, 등록은 연구가 계획됐다는 기록일 뿐 결과가 보고됐다는 뜻이 아니라는 단서를 붙인다. 이 조합을 직접 다룬 연구가 등록돼 있는지가 다음 질문과 직결되므로 그 연결을 한 문장으로 쓴다.

주의. `evidence_depth`의 사람 표적 기록 수와 `class_screen`의 사람 표적 활성 기록 수는 **서로 다른 집합을 센 다른 수치다.** 두 수를 같은 것으로 쓰거나, 한쪽이 다른 쪽과 어긋난다고 쓰지 않는다. 한 문단에 둘을 나란히 놓지 않는다.

이 절의 결과 제시는 표 3과 그림 3이 담당한다. 본문 한 문단은 별도 연구 E01·E03의 PK 관찰로 두 요법의 임상 위해 차이나 상승작용을 추정할 수 없는 이유를 해석한다. Alprazolam 확장의 유전형·PK 자료 E16(정신과 외래환자 23명)과 PK·정신운동 자료 E17(건강한 남성 60명)의 참여자는 서로 다르다. 이 서로 다른 표본이라는 설명을 핵심 두 조합의 측정 부재 주장으로 바꾸지 않는다. 연구 소개와 정량값은 표에서 확인할 수 있다. 표 3은 study/source, population and observed comparison, observed finding, interpretation limit의 네 열로 표시된다. 입력은 각 연구당 객체 한 행(E01, E03, E17, E16)이다. `evidence_id`, `citation_id`, `review_scope`, `source_locator`는 아래 JSON의 고정된 원천 값이다. 각 연구의 모집단과 비교 설계는 코드에서 검증해 표시한다.

**표 3의 각 행은 다음 일곱 개 키만 가진다. 더도 덜도 안 된다.** `evidence_id`, `citation_id`, `review_scope`, `source_locator`, `observed_finding`, `interpretation_limit`, `measurements`. 모집단에 해당하는 키를 쓰지 않는다. `population`이나 `population_and_comparison` 같은 키를 넣으면 실행이 중단된다. 표에 모집단 열이 보이는 것은 코드가 검증된 출처에서 그 값을 채워 넣기 때문이지 작성해야 할 항목이기 때문이 아니다. 직전 실행이 `population_and_comparison`을 넣어 실패했다. Solar는 관찰 및 해석 한계를 직접 작성하고 측정 필드의 값을 제공한다. 네 근거의 인용은 각각의 출처 셀에 표시된다.

**E03의 라벨 소유자를 틀리지 않는다.** E03는 **fluvoxamine 제품 라벨**의 7.2절 안에 있는 lorazepam 항목에 보고된 연구다. lorazepam 제품 라벨이 아니다. 따라서 "the lorazepam label describes", "the lorazepam product label study", "lorazepam 라벨이 보고한다" 같은 표현을 쓰지 않는다. 본문·표·캡션 어디에서든 "the fluvoxamine product label, section 7.2" 또는 "the fluvoxamine label's lorazepam section"처럼 소유자를 fluvoxamine으로 명시한다. 직전 실행이 이 표현을 틀려 실행이 중단됐다.

표 3의 `note`는 빈 문자열이다. 초록 검토(E01·E16·E17)와 라벨 검토(E03 §7.2)는 각 행에 표시한다. E03의 원논문을 확인하지 못했다는 점은 그 행의 해석 한계에 쓴다. E01의 불확실성과 E03의 정성 비교 범위는 해당 행 또는 그림 3 캡션에서 설명한다. E02와 E01의 재인용 관계는 그림 1에 둔다.

표 3 비교 조건의 사실 필드:

| source | participants | compared conditions | reported design detail |
| --- | --- | --- | --- |
| E01 [1] | 8 healthy volunteers | diazepam alone; diazepam during fluvoxamine coadministration | within-subject; same diazepam administration compared under control and coadministration conditions |
| E03 [15] | 12 healthy men | lorazepam alone; lorazepam with fluvoxamine | separate label-described study; original publication not identified |
| E17 [2] | 60 healthy men, 20 per group | fluvoxamine alone; alprazolam alone; coadministration | three parallel groups; genotype stratification not reported |
| E16 [5] | 23 Japanese psychiatric outpatients | alprazolam monotherapy; alprazolam with fluvoxamine | within-patient observations; random ordering not reported in the available abstract |

본문과 캡션은 아래 연구 비교를 해석하며, 배정 순서와 방법은 출처가 확인한 범위에서 설명한다. E01은 동일 참여자의 diazepam 단독 시기와 fluvoxamine 병용 시기를 비교한다.

E01의 정량 결과 두 건은 `measurements`의 객체로만 입력한다. `measure_id`, `endpoint`, `before`, `after`, `unit`, `p`를 아래 값으로 채운다. 조판 코드가 평가변수별로 단독·병용 값, 단위와 p값을 함께 검증하여 관찰 열에 표시한다. E01의 `observed_finding`은 활성 대사체 노출과 모약물 최고 농도 관찰만 서술한다. E03, E17, E16의 `measurements`는 빈 배열이다. 각 행의 `observed_finding`에 해당 연구의 관찰 결과를 설명한다.

| 원자료 행 | 평가변수 | 단독 시 평균 | 병용 시 평균 | 단위 | 보고 p값 |
| --- | --- | --- | --- | --- | --- |
| M01 / E01 | apparent oral clearance | 0.40 | 0.14 | mL/min/kg | p<0.01 |
| M02 / E01 | elimination half-life | 51 | 118 | hours | p<0.01 |

E01 사실: 건강인 8명의 피험자 내 비교에서 활성 대사체 노출이 증가했다. 두 조건의 모약물 최고 농도 기하평균을 비교한 차이는 통계적으로 유의하지 않았다. 검토한 초록은 최고농도 기하평균비의 추정치나 검정 방법·결과를 보고하지 않았다. 불변이나 동등성도 확립되지 않는다. 그림 3에서 계산한 0.35와 약 2.31은 각각 청소율과 반감기 평균의 비율이다. E02는 같은 E01 연구를 재인용한다.

E03: fluvoxamine 제품 라벨 §7.2 [15]가 기술한 별도 건강한 남성 12명 연구다. 약동학적 상호작용은 유의하지 않았다. 병용 시 인지 기능 저하의 관찰 평균은 lorazepam 단독보다 크지 않았다. 이 기술은 두 평균이 같은 경우를 포함하며 인지 저하가 더 작았거나 인지 기능이 향상되었다는 결과를 뜻하지 않는다. Lorazepam 단독에서 인지 기능 저하가 관찰됐다. 원논문 미확인, 동등성·안전성 또는 diazepam 대비 임상 위해는 추정할 수 없다.

E17: 건강한 남성 60명, 20명씩 독립된 세 군에서 alprazolam PK와 정신운동 수행 변화 관찰, 초록에 유전형 층화 결과 미보고. E16: 일본인 정신과 외래환자 23명에서 CYP2C19 대립유전자군과 두 약물 농도 측정. 유전형군별로 달랐던 변동성은 alprazolam의 농도 변화에 해당한다. 평균의 유전형–치료 상호작용 계수와 유전형별 임상 위해는 이 결과와 구별한다. E16과 E17의 참여자 집단은 서로 다르다.

그림 3 왼쪽의 두 비율은 E01의 청소율·반감기 평균에서 계산했다. 오른쪽은 fluvoxamine 제품 라벨 §7.2의 별도 lorazepam 정성 비교 결과다 [1,15]. E01의 p값은 조건 간 차이에 관한 값이고 비율의 정밀도 검정이 아니다. 검토한 초록은 CI·SD·개별 자료를 보고하지 않는다. 캡션에는 이 세 사실을 각각 한 번 설명한다.

## Section 5: psychiatric and individual-difference interpretation

두 문단과 그림 4·5 캡션으로 구성한다. 첫 문단은 OCD 적응증과 Open Targets의 채널별 근거 분포가 뜻하는 바를 해석한다. 둘째 문단은 E05 [4], E04 [6], E06 [10]의 약물–유전자–근거 관계를 설명하고 각 출처를 붙인다. 이어 E16 [5]와 E17 [2]의 서로 다른 참여자·평가변수를 구분한다. 그림 4 캡션은 축·척도·결측과 해석 한계, 그림 5 캡션은 범주 행렬과 연구별 공동 측정 관계를 설명한다. 글의 분량이나 편집상 선택을 연구 결과처럼 서술하지 않는다.

The OCD indication comes from [15]. For MONDO_0008114, Open Targets association datasourceScores and individual evidence records were retrieved through separate API queries [20]. The project retained 302 evidence records; it used the separately retrieved scores as supplied by Open Targets. The project did not calculate those scores from the 302 records or establish that these records are their complete scoring inputs. Scores summarize database associations; evidence-row counts describe the retrieved subset. Neither gives causal probabilities or adverse-event risks. Missing scores remain missing. Clinical precedent can reuse indication/target evidence. Figure 4 has four source columns: clinical_precedence, europepmc, eva and impc.

유전자별 해석은 반환된 채널과 점수의 관찰 범위에 한정한다. CYP2C19, CYP2D6, CYP3A4, UGT2B15는 이번 추출에서 Europe PMC 점수만 반환됐다. GABRG2/GABRA1/GABRA2에는 낮은 Europe PMC 점수가 있고, GABRB2/GABRA3/GABRA5에는 이 채널의 반환 점수가 없다. 여섯 GABA 유전자의 clinical_precedence 점수는 약 0.5573이다. SLC6A4에는 여러 채널의 점수가 있다. 이 분포는 포착한 근거 채널의 차이를 보여주며, 낮은 점수나 결측만으로 원인·감수성 좌위 지위·개인별 부작용 위험을 판단할 수 없다. 같은 문단 안에서 대사 유전자의 단일 채널 관찰을 다른 말로 다시 선언하지 않는다.

둘째 문단의 근거 관계:
- E05 [4]: diazepam + diltiazem. CYP2C19는 유전형을 분석했고, CYP3A4는 diltiazem의 약리학적 억제 대상이었다.
- E04 [6]: lorazepam의 UGT2B15 유전형–청소율 연관, fluvoxamine과 다른 연구 상대약(valproate/rifampin).
- E06 [10]: fluvoxamine–CYP2D6의 CPIC 가이드라인 종합 근거. E07 [11]은 별도 사람 간 microsome에서 관찰한 CYP2C19 탐침 대사 억제 연구다. 둘째 문단에서 E07 결과를 설명하는 문장에는 [11]을 함께 표기한다.
- E16 [5]과 E17 [2]는 모두 alprazolam–fluvoxamine을 다룬다. E16은 CYP2C19 유전형을 분석한 정신과 외래환자의 농도 변화 변동성이다. 두 약물 농도를 측정했으나 유전형군별 변동성 결과는 alprazolam 농도 변화에 한정되며 유전형별 임상 위해는 초록에 보고되지 않았다. E17은 별도 건강인 표본의 PK·정신운동 결과이며 유전형 층화는 초록에 보고되지 않았다.
- 핵심 두 조합에서 유전형별 임상 위해는 이번 추출의 근거로 확립되지 않았다. 다른 상대약 연구와 단일 약물 PGx는 해당 조합의 개인별 위해를 추정하는 자료가 아니다.



그림 5는 네 약물과 네 근거 유형의 범주 행렬이다. 행·열과 범례를 읽는 방법을 간단히 설명하고 다음 출처별 공동 측정 관계를 확인한다. 아래는 검수 표이며 세 행을 여러 문장으로 반복 번역하는 지시가 아니다.

| 출처 | 동일 표본에서 관찰한 항목 | 표본의 구분 |
| --- | --- | --- |
| E03 [15] | lorazepam PK와 인지 결과 | fluvoxamine 라벨에 기술된 별도 연구 |
| E16 [5] | alprazolam PK와 CYP2C19 유전형별 농도 변화 변동성 | 정신과 외래환자 23명 |
| E17 [2] | alprazolam PK와 정신운동 결과 | E16과 다른 건강한 남성 60명 |

캡션은 이 관계와 핵심 조합의 유전형별 임상 위해 미확립을 한 번씩만 설명한다. 이미 설명한 E16/E17 차이를 다시 문장 끝에 덧붙이지 않는다. 다른 상대약 연구·가이드라인 인용 [4,6,10]을 쓰면 개별 약물 PGx 열을 설명하는 바로 그 문구에 붙인다. 그림 4의 결측과 수치 0의 차이도 캡션 한 곳에서만 설명한다.

## Section 6: conclusions and testable next question

종합 판단 한 문단, 하나의 design 객체, 하나의 design_notes 객체를 작성한다. 설계 참고 문장 세 개의 합계는 코드가 85단어 이하로 검사한다. 절 제목에 결론이라는 기능이 드러나게 한다. 종합 문단은 이 분석이 연구 질문에 준 답으로 시작하고 한계 나열로 시작하지 않는다. 답, 기전 가설, 두 출처 제거의 의미와 일반화 한계를 이 순서로 결합한다. 저자성과 실행 명령을 담는 기술 문단은 뒤에 자동 표시된다.

1. 종합 결론과 한계: 첫 문단은 후속 기전 가설에서 시작한다. Diazepam의 CYP2C19/CYP3A4 관련 **oxidative metabolism**과 lorazepam의 UGT2B15 관련 **glucuronidation**을 이름으로 밝히고, fluvoxamine의 산화효소 억제 근거와 별도 사람 PK 관찰이 어떤 검증 질문을 뒷받침하는지 설명한다.

   인용은 주장별로 분리해 붙인다. 하나의 묶음으로 몰아 쓰지 않는다.
   - diazepam의 산화대사 경로 → [4]
   - lorazepam의 UGT2B15 글루쿠론화 → [6]
   - **fluvoxamine의 산화효소 억제** → [11](사람 간 microsome의 CYP2C19 탐침 억제)과 [15](제품 라벨의 억제 주석)만 쓴다
   - diazepam/fluvoxamine 직접 사람 PK 관찰 → [1]

   [4]는 diltiazem이 CYP3A4를 억제한 연구다. **fluvoxamine 억제의 근거가 아니므로 그 주장에 인용하지 않는다.** [4]를 쓰려면 diazepam이 CYP3A4 억제에 반응한다는 맥락임을 문장에서 분명히 밝힌다. 개별 약물 assay의 엄격 기준에서 정량 적격 기록 50개가 남았고 정렬된 공유 맥락은 0개였다. 별도의 출처 제외 분석은 비활성 기록도 포함한 전체 스크리닝 기록 820개에서 약물 쌍별 공유 표적 ID의 변화를 검사했다. 두 결과의 해석은 각 분석의 입력과 집계 단위에 맞춰 서술한다. E01과 재인용 E02를 제외하면 diazepam PK 추정의 포함 근거가 사라진다. 라벨을 제외하면 lorazepam PK·인지 관찰의 포함 근거는 사라지고 E01은 남는다. 이는 근거의 가용성 분석이다 [1,15]. 비체계적 검색, 초록·라벨 검토와 별도 연구의 작은 표본이 일반화를 제한한다.
2. 미검증 관찰 가설: 아래 design 객체의 짧은 사실 필드를 채운다. status="untested observational design", population="psychiatric outpatients", index_event="new clinically recorded fluvoxamine prescription", group_a="existing diazepam users", group_b="existing lorazepam users", outcome="standardized psychomotor performance", window_days=14, greater_deterioration_in="group_a". index_event는 두 군 모두에 적용되는 공통 시작 시점이다. 예측은 A군의 악화가 B군보다 크다는 방향이며 아직 검증하지 않았다.
   design_notes는 각 키마다 정확히 한 문장을 새로 작성한다: data_status는 기존 진료 기록을 사용할 계획이나 이 프로젝트에서 아직 수집하지 않았음을, adjustment는 baseline performance, age, indication, other sedatives, exposure duration 및 가능하면 PK/genotype을, interpretation은 정밀한 near-null 또는 반대 방향 추정이 가설을 약화하고 넓은 구간은 불확실한 결과임을 설명한다. 이 세 문장에 모집단·두 비교군·새 처방·결과 지표·14일·방향을 다시 나열하지 않는다. design에 이미 표시된 정보는 그대로 두고 새로운 해석에만 분량을 사용한다. 설계가 지시문이나 과제 안내에서 비롯되었다는 설명은 출판할 문장이 아니다.

## NEW CONTENT JSON 형식

최상위 `facts` 객체에는 근거 요약의 `report_facts` 값을 같은 키와 JSON 타입으로 옮긴다. 표 제목, 표 2 추출 건수, 표 3의 표본과 실제 비교 설계, 검증된 근거 범위와 기술 문단은 코드가 표시한다. 표 3의 행은 아래 필드만 작성한다. E01에서 두 평가변수의 수치 쌍은 측정 필드에 담고, 관찰 문장에는 활성 대사체와 모약물 최고농도처럼 별도로 보고된 결과를 기술한다. 직접 작성하는 문장에는 독자가 이해할 과학적 연결과 해석을 적는다.

스키마 키와 필드 구조를 유지하고 표시할 값은 줄바꿈·Markdown·HTML 없이 영문으로 새로 작성한다. 표 1은 문자열 배열 행, 표 2와 표 3은 아래처럼 객체 행이다. 3·5·6절의 `table`은 null이다. 그림 캡션 수는 [0,1,1,1,2,0], 본문 문단 수는 [2,1,1,1,2,1]이다. 6절은 `design`과 `design_notes`를 추가한다. 150단어 이하의 초록에 질문·연결 방법·비교 가능성과 출처 의존성·E01 관찰 수치·이 분석이 준 답을 담는다.

{
 "schema_version":9, "title":"", "abstract_heading":"Abstract", "abstract":"",
 "facts":{
  "ot_ids":{"queried":12,"matched":11,"no_return":1},
  "strict_filter":{"endpoints":["Ki","Kd","IC50","EC50"],"relation":"=","unit":"nM","positive_only":true,"allowed_validity":["","Manually validated"],"exclude_potential_duplicates":true},
  "e01_design":{"evidence_id":"E01","comparison_design":"Within-person control versus single diazepam administration during repeated fluvoxamine treatment."},
  "identity_scope":{"incb_pubchem":["alprazolam","codeine","diazepam","lorazepam","methadone","methylphenidate"],"chembl":["diazepam","fluvoxamine","lorazepam"],"external_partner":"fluvoxamine"}
 },
 "sections":[
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["1","15","2","5"]},{"text":"", "citation_ids":["3","12","14","13","7"]}], "table":{"columns":[], "rows":[], "note":"Identity lookup 2026-11-30 UTC. Yellow List: 197 rows. Green List: 176 rows. Six INCB anchors were selected from 373 list rows. List rows can refer to the same compound. External fluvoxamine (PubChem CID 5324346) has no classroom INCB row. Full InChIKeys match for the selected INCB anchors. External fluvoxamine has separate free-form (CID 5324346) and maleate (CID 9560989) records.", "citation_ids":["16","23","24"]}, "figures":[]},
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["4","16","17","18","19","20","23","24"]}], "table":{"columns":["Source","Extracted information","Connection/use"], "rows":[
   {"source":"Classroom crosswalk","connection":"","citation_ids":["23","24"]},
   {"source":"PubChem","connection":"","citation_ids":["16"]},
   {"source":"ChEMBL","connection":"","citation_ids":["17"]},
   {"source":"UniProt","connection":"","citation_ids":["18"]},
   {"source":"Reactome","connection":"","citation_ids":["19"]},
   {"source":"Open Targets","connection":"","citation_ids":["20"]},
   {"source":"ClinPGx","connection":"","citation_ids":["21"]},
   {"source":"CPIC","connection":"","citation_ids":["22"]},
   {"source":"PubMed","connection":"","citation_ids":["25"]},
   {"source":"DailyMed","connection":"","citation_ids":["15"]}
  ], "note":"", "citation_ids":["23","24","16","17","18","19","20","21","22","25","15"]}, "figures":[{"caption":"", "citation_ids":["4","11","6","1","15","16","17","18","19","23"]}]},
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["17"]}], "table":null, "figures":[{"caption":"", "citation_ids":["17"]}]},
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["1","15","2","5"]}], "table":{"columns":["Study/source","Population and observed comparison","Observed finding","Interpretation limit"], "rows":[
   {"evidence_id":"E01","citation_id":"1","review_scope":"abstract_checked","source_locator":"Abstract: control versus concurrent fluvoxamine","observed_finding":"","interpretation_limit":"","measurements":[{"measure_id":"M01","endpoint":"apparent oral clearance","before":"0.40","after":"0.14","unit":"mL/min/kg","p":"p<0.01"},{"measure_id":"M02","endpoint":"elimination half-life","before":"51","after":"118","unit":"hours","p":"p<0.01"}]},
   {"evidence_id":"E03","citation_id":"15","review_scope":"full_label_section_checked","source_locator":"SPL section 7.2 / Lorazepam","observed_finding":"","interpretation_limit":"","measurements":[]},
   {"evidence_id":"E17","citation_id":"2","review_scope":"abstract_checked","source_locator":"Abstract: three parallel groups, repeated administration","observed_finding":"","interpretation_limit":"","measurements":[]},
   {"evidence_id":"E16","citation_id":"5","review_scope":"abstract_checked","source_locator":"Abstract: within-patient monotherapy and coadministration observations","observed_finding":"","interpretation_limit":"","measurements":[]}
  ], "note":"", "citation_ids":[]}, "figures":[{"caption":"", "citation_ids":["1","15"]}]},
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["15","20"]},{"text":"", "citation_ids":["4","6","10","5","2"]}], "table":null, "figures":[{"caption":"", "citation_ids":["20"]},{"caption":"", "citation_ids":["1","15","4","6","10","5","2"]}]},
  {"heading":"", "paragraphs":[{"text":"", "citation_ids":["17","1","15","4","6","11"]}], "design":{"status":"untested observational design","population":"psychiatric outpatients","index_event":"new clinically recorded fluvoxamine prescription","group_a":"existing diazepam users","group_b":"existing lorazepam users","outcome":"standardized psychomotor performance","window_days":14,"greater_deterioration_in":"group_a"}, "design_notes":{"data_status":"","adjustment":"","interpretation":""}, "table":null, "figures":[]}
 ],
 "references_heading":"References"
}

반환 전 확인할 값은 schema_version=9, 여섯 절, 그림 캡션 다섯 개, 표 2의 출처별 연결 역할과 인용, 6절 종합 문단 하나와 관찰 설계다. 표 1 주석의 조회일·목록별 행 수·외부 fluvoxamine CID, E01 평가변수별 값·단위·p값, 각 임상 연구의 출처 범위와 인용을 대조한다. 새 JSON만 반환한다.
