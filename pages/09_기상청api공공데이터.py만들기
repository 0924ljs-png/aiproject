import streamlit as st
import urllib.request
import urllib.parse
import json
import datetime
import html

# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="오늘의 날씨 한눈에!",
    page_icon="☁️",
    layout="wide"
)

KMA_BASE_URL = (
    "https://apis.data.go.kr/1360000/"
    "VilageFcstInfoService_2.0"
)

# ==========================================
# 2. 지역별 기상청 격자 좌표
# ==========================================

REGIONS = {
    "서울특별시": {
        "강남구": (61,126), "강동구": (62,126),
        "강북구": (61,128), "강서구": (58,126),
        "관악구": (59,125), "광진구": (62,126),
        "구로구": (58,125), "금천구": (59,124),
        "노원구": (61,129), "도봉구": (61,129),
        "동대문구": (61,127), "동작구": (59,125),
        "마포구": (59,127), "서대문구": (59,127),
        "서초구": (61,125), "성동구": (61,127),
        "성북구": (60,128), "송파구": (62,126),
        "양천구": (58,126), "영등포구": (58,126),
        "용산구": (60,126), "은평구": (59,127),
        "종로구": (60,127), "중구": (60,127),
        "중랑구": (62,128)
    },
    "부산광역시": {
        "중구": (98,76), "해운대구": (99,75),
        "부산진구": (97,76), "동래구": (98,77),
        "남구": (98,75), "북구": (96,78),
        "사하구": (96,74), "금정구": (98,78),
        "기장군": (100,77)
    },
    "대구광역시": {
        "중구": (89,90), "동구": (90,91),
        "서구": (88,90), "남구": (89,90),
        "북구": (89,91), "수성구": (89,90),
        "달서구": (88,89), "달성군": (86,88),
        "군위군": (91,105)
    },
    "인천광역시": {
        "중구": (54,125), "동구": (54,125),
        "미추홀구": (54,124), "연수구": (55,123),
        "남동구": (56,124), "부평구": (55,125),
        "계양구": (56,126), "서구": (55,126),
        "강화군": (51,130), "옹진군": (51,124)
    },
    "광주광역시": {
        "동구": (60,74), "서구": (59,74),
        "남구": (59,73), "북구": (59,75),
        "광산구": (57,74)
    },
    "대전광역시": {
        "동구": (68,100), "중구": (67,100),
        "서구": (67,100), "유성구": (67,101),
        "대덕구": (68,101)
    },
    "울산광역시": {
        "중구": (102,84), "남구": (102,84),
        "동구": (104,83), "북구": (103,85),
        "울주군": (101,83)
    },
    "세종특별자치시": {
        "세종시": (66,103)
    },
    "경기도": {
        "수원시": (60,121), "성남시": (63,124),
        "고양시": (57,128), "용인시": (64,119),
        "부천시": (56,125), "안양시": (59,123),
        "안산시": (58,121), "남양주시": (64,128),
        "화성시": (57,119), "평택시": (62,114),
        "의정부시": (61,130), "파주시": (56,131),
        "김포시": (55,128), "광주시": (65,123),
        "하남시": (64,126), "이천시": (68,121),
        "안성시": (65,115), "양주시": (61,131),
        "구리시": (62,127), "포천시": (64,134),
        "가평군": (69,133), "양평군": (69,125),
        "여주시": (71,121), "오산시": (62,118),
        "군포시": (59,122), "의왕시": (60,122),
        "과천시": (60,124)
    },
    "강원특별자치도": {
        "춘천시": (73,134), "원주시": (76,122),
        "강릉시": (92,131), "속초시": (87,141),
        "동해시": (97,127), "태백시": (95,119),
        "홍천군": (75,130), "횡성군": (77,125),
        "평창군": (84,122), "정선군": (89,123),
        "철원군": (65,139), "화천군": (72,139),
        "양구군": (77,139), "인제군": (80,138),
        "고성군": (85,145), "양양군": (88,138),
        "영월군": (86,119), "삼척시": (98,125)
    },
    "충청북도": {
        "청주시": (69,106), "충주시": (76,114),
        "제천시": (81,118), "보은군": (73,103),
        "옥천군": (71,99), "영동군": (74,97),
        "증평군": (71,110), "진천군": (68,111),
        "괴산군": (74,111), "음성군": (72,113),
        "단양군": (84,115)
    },
    "충청남도": {
        "천안시": (63,110), "공주시": (63,102),
        "보령시": (54,100), "아산시": (60,110),
        "서산시": (51,110), "논산시": (62,97),
        "계룡시": (65,99), "당진시": (54,112),
        "금산군": (69,95), "부여군": (59,99),
        "서천군": (55,94), "청양군": (57,103),
        "홍성군": (55,106), "예산군": (58,107),
        "태안군": (48,109)
    },
    "전북특별자치도": {
        "전주시": (63,89), "군산시": (56,92),
        "익산시": (60,91), "정읍시": (58,83),
        "남원시": (68,80), "김제시": (59,88),
        "완주군": (63,90), "진안군": (68,88),
        "무주군": (72,93), "장수군": (70,85),
        "임실군": (66,84), "순창군": (63,79),
        "고창군": (56,80), "부안군": (56,87)
    },
    "전라남도": {
        "목포시": (50,67), "여수시": (73,66),
        "순천시": (70,70), "나주시": (56,71),
        "광양시": (73,70), "담양군": (61,78),
        "곡성군": (66,77), "구례군": (69,75),
        "고흥군": (66,62), "보성군": (62,66),
        "화순군": (61,72), "장흥군": (59,64),
        "강진군": (57,63), "해남군": (54,61),
        "영암군": (56,66), "무안군": (53,71),
        "함평군": (52,72), "영광군": (52,77),
        "장성군": (57,77), "완도군": (57,56),
        "진도군": (48,59), "신안군": (50,66)
    },
    "경상북도": {
        "포항시": (102,94), "경주시": (100,91),
        "김천시": (80,96), "안동시": (91,106),
        "구미시": (84,96), "영주시": (89,111),
        "영천시": (95,93), "상주시": (81,102),
        "문경시": (81,106), "경산시": (91,91),
        "의성군": (90,101), "청송군": (96,103),
        "영양군": (97,108), "영덕군": (102,103),
        "청도군": (91,86), "고령군": (83,87),
        "성주군": (81,91), "칠곡군": (85,93),
        "예천군": (86,107), "봉화군": (90,113),
        "울진군": (102,115), "울릉군": (127,127)
    },
    "경상남도": {
        "창원시": (90,77), "진주시": (81,75),
        "통영시": (87,68), "사천시": (80,71),
        "김해시": (95,77), "밀양시": (92,83),
        "거제시": (90,69), "양산시": (97,79),
        "의령군": (83,78), "함안군": (86,77),
        "창녕군": (87,83), "고성군": (85,71),
        "남해군": (77,68), "하동군": (74,73),
        "산청군": (76,80), "함양군": (74,82),
        "거창군": (77,86), "합천군": (81,84)
    },
    "제주특별자치도": {
        "제주시": (53,38), "서귀포시": (52,33)
    }
}

# ==========================================
# 3. 파스텔 디자인
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        180deg,
        #eef8ff 0%,
        #f8faff 55%,
        #fff9fc 100%
    );
}
.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}
h1, h2, h3 {
    color: #315b7d;
}
.hero {
    background: linear-gradient(
        135deg,
        #c8e8ff,
        #e5eaff 55%,
        #fce5f1
    );
    border: 1px solid #d9eaff;
    border-radius: 26px;
    padding: 28px 30px;
    margin-bottom: 18px;
}
.hero-title {
    font-size: 2.1rem;
    font-weight: 800;
    color: #315b7d;
}
.hero-sub {
    color: #54718b;
    font-size: 1rem;
}
.weather-card {
    background: white;
    border: 1px solid #dceaf6;
    border-radius: 22px;
    padding: 20px;
    text-align: center;
}
.big-temp {
    font-size: 3.4rem;
    font-weight: 800;
    color: #315b7d;
}
.weather-icon {
    font-size: 3.2rem;
}
.day-card {
    background: white;
    border: 1px solid #dceaf6;
    border-radius: 22px;
    padding: 18px;
    margin-bottom: 15px;
}
.slot {
    background: #f4f9ff;
    border: 1px solid #e4eff8;
    border-radius: 16px;
    padding: 13px;
    min-height: 135px;
}
.pill {
    display: inline-block;
    padding: 5px 10px;
    border-radius: 99px;
    background: #e7f3ff;
    color: #426c91;
    font-size: .82rem;
}
.tip {
    background: #fff8e8;
    border: 1px solid #f4e6c5;
    border-radius: 18px;
    padding: 16px;
    color: #725d36;
}
.small-note {
    color: #7891a7;
    font-size: .82rem;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #dceaf6;
    border-radius: 16px;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. API 인증키 불러오기
# ==========================================

def get_secret(key_name):
    try:
        return str(st.secrets[key_name]).strip()
    except Exception:
        return ""


kma_key = get_secret("kma_api")
air_key = get_secret("airkorea_api")


# ==========================================
# 5. API 공통 요청 함수
# ==========================================

def request_json(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "StreamlitWeatherApp"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        result = response.read().decode("utf-8")

    return json.loads(result)


def kma_request(endpoint, params, service_key):
    params = dict(params)

    params["serviceKey"] = urllib.parse.unquote(
        service_key
    )

    url = (
        KMA_BASE_URL
        + "/"
        + endpoint
        + "?"
        + urllib.parse.urlencode(params)
    )

    data = request_json(url)

    header = data.get("response", {}).get("header", {})

    if header.get("resultCode") not in ("00", "0", None):
        raise RuntimeError(
            "기상청 API 오류: "
            + str(header.get("resultCode"))
            + " / "
            + str(header.get("resultMsg"))
        )

    items = (
        data.get("response", {})
        .get("body", {})
        .get("items", {})
        .get("item", [])
    )

    if isinstance(items, dict):
        items = [items]

    if not items:
        raise RuntimeError(
            "기상청 예보 자료가 없습니다."
        )

    return items


# ==========================================
# 6. 기상청 발표시간 계산
# ==========================================

def latest_kma_base_time(now):
    available_times = [2, 5, 8, 11, 14, 17, 20, 23]

    check_time = now - datetime.timedelta(minutes=10)

    candidates = []

    for hour in available_times:
        candidate = check_time.replace(
            hour=hour,
            minute=0,
            second=0,
            microsecond=0
        )

        if candidate <= check_time:
            candidates.append(candidate)

    if candidates:
        chosen = max(candidates)
    else:
        previous_day = (
            check_time.date()
            - datetime.timedelta(days=1)
        )

        chosen = datetime.datetime.combine(
            previous_day,
            datetime.time(23, 0)
        )

    return (
        chosen.strftime("%Y%m%d"),
        chosen.strftime("%H00")
    )


def latest_obs_base_time(now):
    check_time = now - datetime.timedelta(minutes=10)

    chosen = check_time.replace(
        minute=0,
        second=0,
        microsecond=0
    )

    return (
        chosen.strftime("%Y%m%d"),
        chosen.strftime("%H00")
    )


# ==========================================
# 7. 단기예보 데이터 가져오기
# ==========================================

@st.cache_data(ttl=600)
def get_forecast(nx, ny, service_key, base_date, base_time):
    return kma_request(
        "getVilageFcst",
        {
            "pageNo": 1,
            "numOfRows": 1000,
            "dataType": "JSON",
            "base_date": base_date,
            "base_time": base_time,
            "nx": nx,
            "ny": ny
        },
        service_key
    )


# ==========================================
# 8. 현재 날씨 가져오기
# ==========================================

@st.cache_data(ttl=300)
def get_current_weather(nx, ny, service_key, base_date, base_time):
    try:
        items = kma_request(
            "getUltraSrtNcst",
            {
                "pageNo": 1,
                "numOfRows": 100,
                "dataType": "JSON",
                "base_date": base_date,
                "base_time": base_time,
                "nx": nx,
                "ny": ny
            },
            service_key
        )

        return {
            item["category"]: item["obsrValue"]
            for item in items
        }

    except Exception:
        return {}


# ==========================================
# 9. 날씨 이름과 아이콘
# ==========================================

def weather_text(sky, pty):
    try:
        pty = int(float(pty or 0))
    except (ValueError, TypeError):
        pty = 0

    try:
        sky = int(float(sky or 1))
    except (ValueError, TypeError):
        sky = 1

    if pty == 1:
        return "비", "🌧️"
    elif pty == 2:
        return "비/눈", "🌨️"
    elif pty == 3:
        return "눈", "❄️"
    elif pty == 4:
        return "소나기", "🌦️"
    elif pty == 5:
        return "빗방울", "🌦️"
    elif pty == 6:
        return "빗방울과 눈날림", "🌨️"
    elif pty == 7:
        return "눈날림", "🌨️"
    elif sky == 1:
        return "맑음", "☀️"
    elif sky == 3:
        return "구름 많음", "⛅"
    elif sky == 4:
        return "흐림", "☁️"

    return "날씨 정보", "🌤️"


# ==========================================
# 10. 숫자 변환
# ==========================================

def to_number(value):
    try:
        if value in (
            None, "", "-", "강수없음", "적설없음"
        ):
            return None

        return float(value)

    except (ValueError, TypeError):
        return None


# ==========================================
# 11. 예보 데이터 정리
# ==========================================

def make_forecast_table(items):
    table = {}

    for item in items:
        date_text = item.get("fcstDate")
        time_text = item.get("fcstTime")
        category = item.get("category")
        value = item.get("fcstValue")

        if not date_text or not time_text:
            continue

        key = (date_text, time_text)

        if key not in table:
            table[key] = {}

        table[key][category] = value

    return table


def find_nearest_record(table, date_obj, target_hour):
    target = datetime.datetime.combine(
        date_obj,
        datetime.time(target_hour, 0)
    )

    candidates = []

    for (date_text, time_text), values in table.items():
        try:
            record_time = datetime.datetime.strptime(
                date_text + time_text,
                "%Y%m%d%H%M"
            )
        except ValueError:
            continue

        if (
            record_time.date() == date_obj
            and "TMP" in values
        ):
            difference = abs(
                (record_time - target).total_seconds()
            )

            candidates.append(
                (difference, values)
            )

    if not candidates:
        return None

    candidates.sort(key=lambda x: x[0])

    return candidates[0][1]


def daily_min_max(table, date_obj):
    date_text = date_obj.strftime("%Y%m%d")

    minimums = []
    maximums = []
    temperatures = []

    for (date, time), values in table.items():
        if date != date_text:
            continue

        low = to_number(values.get("TMN"))
        high = to_number(values.get("TMX"))
        temp = to_number(values.get("TMP"))

        if low is not None:
            minimums.append(low)

        if high is not None:
            maximums.append(high)

        if temp is not None:
            temperatures.append(temp)

    low = (
        min(minimums)
        if minimums
        else min(temperatures) if temperatures else None
    )

    high = (
        max(maximums)
        if maximums
        else max(temperatures) if temperatures else None
    )

    return low, high


# ==========================================
# 12. 옷차림 추천
# ==========================================

def clothing_tip(temp, rain_probability=0):
    if temp is None:
        return "예보를 확인한 뒤 편안한 옷을 선택해 주세요."

    if temp < 0:
        tip = "두꺼운 외투와 목도리, 장갑을 추천해요."
    elif temp < 7:
        tip = "코트나 두꺼운 재킷을 추천해요."
    elif temp < 12:
        tip = "가벼운 재킷이나 니트가 좋아요."
    elif temp < 17:
        tip = "얇은 재킷이나 가디건을 준비해요."
    elif temp < 23:
        tip = "긴소매 셔츠나 얇은 겉옷이 좋아요."
    elif temp < 28:
        tip = "반소매와 가벼운 옷차림이 편안해요."
    else:
        tip = "통풍이 잘되는 시원한 옷을 추천해요."

    if rain_probability >= 50:
        tip += " 우산도 챙겨 주세요."

    return tip


# ==========================================
# 13. 외출하기 좋은 시간 추천
# ==========================================

def outing_tip(records):
    candidates = []

    for label, values in records:
        if not values:
            continue

        temp = to_number(values.get("TMP"))
        pop = to_number(values.get("POP")) or 0
        pty = to_number(values.get("PTY")) or 0

        if temp is None:
            continue

        if temp < 18:
            score = 100 - pop * 1.2 - (18 - temp)
        else:
            score = 100 - pop * 1.2 - (temp - 25)

        if pty > 0:
            score -= 30

        candidates.append(
            (score, label, temp, pop)
        )

    if not candidates:
        return "시간대별 예보 자료가 부족해요."

    candidates.sort(reverse=True)

    best = candidates[0]

    return (
        "{} 시간대가 비교적 좋아 보여요. "
        "예상 기온은 {:.1f}℃, 강수확률은 {:.0f}%예요."
    ).format(
        best[1], best[2], best[3]
    )


# ==========================================
# 14. 미세먼지 API
# ==========================================

AIR_SIDO_NAMES = {
    "서울특별시": "서울",
    "부산광역시": "부산",
    "대구광역시": "대구",
    "인천광역시": "인천",
    "광주광역시": "광주",
    "대전광역시": "대전",
    "울산광역시": "울산",
    "세종특별자치시": "세종",
    "경기도": "경기",
    "강원특별자치도": "강원",
    "충청북도": "충북",
    "충청남도": "충남",
    "전북특별자치도": "전북",
    "전라남도": "전남",
    "경상북도": "경북",
    "경상남도": "경남",
    "제주특별자치도": "제주"
}


@st.cache_data(ttl=1800)
def get_air_quality(sido_name, api_key):
    endpoint = (
        "https://apis.data.go.kr/B552584/"
        "ArpltnInforInqireSvc/"
        "getCtprvnRltmMesureDnsty"
    )

    params = {
        "serviceKey": urllib.parse.unquote(api_key),
        "returnType": "json",
        "numOfRows": 100,
        "pageNo": 1,
        "sidoName": sido_name,
        "ver": "1.0"
    }

    url = (
        endpoint
        + "?"
        + urllib.parse.urlencode(params)
    )

    data = request_json(url)

    items = (
        data.get("response", {})
        .get("body", {})
        .get("items", [])
    )

    if isinstance(items, dict):
        items = [items]

    for item in items:
        pm10 = to_number(item.get("pm10Value"))
        pm25 = to_number(item.get("pm25Value"))

        if pm10 is not None or pm25 is not None:
            return {
                "station": item.get("stationName", "지역 측정소"),
                "pm10": pm10,
                "pm25": pm25,
                "time": item.get("dataTime", "")
            }

    return None


def air_grade(value, pollutant):
    if value is None:
        return "정보 없음"

    if pollutant == "pm10":
        if value <= 30:
            return "좋음"
        elif value <= 80:
            return "보통"
        elif value <= 150:
            return "나쁨"
        else:
            return "매우 나쁨"

    else:
        if value <= 15:
            return "좋음"
        elif value <= 35:
            return "보통"
        elif value <= 75:
            return "나쁨"
        else:
            return "매우 나쁨"


# ==========================================
# 15. 메인 화면
# ==========================================

st.markdown("""
<div class="hero">
    <div class="hero-title">
        ☁️ 오늘의 날씨 한눈에!
    </div>
    <div class="hero-sub">
        내가 선택한 지역의 오늘 날씨와 3일 예보를 확인해요.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 16. 지역 선택
# ==========================================

st.sidebar.markdown("## 🗺️ 지역 선택")

province = st.sidebar.selectbox(
    "① 시·도 선택",
    list(REGIONS.keys())
)

district = st.sidebar.selectbox(
    "② 시·군·구 선택",
    list(REGIONS[province].keys())
)

nx, ny = REGIONS[province][district]

st.sidebar.markdown("---")
st.sidebar.markdown("### 🔑 API 연결 상태")

if kma_key:
    st.sidebar.success("기상청 API 키 확인 완료")
else:
    st.sidebar.error("kma_api 키가 없습니다.")

if air_key:
    st.sidebar.success("에어코리아 API 키 확인 완료")
else:
    st.sidebar.info(
        "airkorea_api 키가 없어 미세먼지는 표시되지 않습니다."
    )


st.markdown(
    '<span class="pill">📍 선택 지역</span> '
    '<b>{} {}</b>'.format(
        html.escape(province),
        html.escape(district)
    ),
    unsafe_allow_html=True
)


# ==========================================
# 17. 기상청 API 연결
# ==========================================

if not kma_key:
    st.error(
        "Streamlit Secrets에 kma_api 키를 저장해 주세요."
    )
    st.stop()


KST = datetime.timezone(
    datetime.timedelta(hours=9)
)

now = datetime.datetime.now(KST).replace(
    tzinfo=None
)

base_date, base_time = latest_kma_base_time(now)
obs_date, obs_time = latest_obs_base_time(now)


with st.spinner("🌤️ 날씨 정보를 불러오고 있어요..."):

    try:
        forecast_items = get_forecast(
            nx, ny, kma_key,
            base_date, base_time
        )

        forecast_table = make_forecast_table(
            forecast_items
        )

        observation = get_current_weather(
            nx, ny, kma_key,
            obs_date, obs_time
        )

    except Exception as e:
        st.error("날씨 정보를 불러오지 못했어요.")
        st.code(str(e))
        st.info(
            "API 인증키, 활용 신청 상태, 호출 한도와 "
            "지역 좌표를 확인해 주세요."
        )
        st.stop()


# ==========================================
# 18. 오늘부터 3일 날짜 설정
# ==========================================

today = now.date()

dates = [
    today + datetime.timedelta(days=i)
    for i in range(3)
]


# ==========================================
# 19. 현재 날씨 데이터 정리
# ==========================================

current_temp = to_number(
    observation.get("T1H")
)

current_humidity = to_number(
    observation.get("REH")
)

current_wind = to_number(
    observation.get("WSD")
)

current_rain = to_number(
    observation.get("RN1")
)

nearest_forecast = find_nearest_record(
    forecast_table,
    today,
    now.hour
)

if current_temp is None and nearest_forecast:
    current_temp = to_number(
        nearest_forecast.get("TMP")
    )

representative = nearest_forecast or {}

if not representative:
    for hour in [8, 13, 19]:
        representative = find_nearest_record(
            forecast_table, today, hour
        )
        if representative:
            break

sky = representative.get("SKY", "1")
pty = representative.get("PTY", "0")

weather_name, weather_icon = weather_text(
    sky, pty
)

low, high = daily_min_max(
    forecast_table, today
)

if current_humidity is None:
    current_humidity = to_number(
        representative.get("REH")
    )

pop_now = to_number(
    representative.get("POP")
) or 0


# ==========================================
# 20. 오늘의 날씨 대시보드
# ==========================================

st.markdown("## 🌞 오늘의 날씨")

st.caption(
    "현재 기온은 실황 자료를 우선 사용하며, "
    "자료가 없으면 예보로 대체합니다."
)

c1, c2 = st.columns([1.25, 2])

with c1:

    temp_text = (
        "--°"
        if current_temp is None
        else "{:.1f}°".format(current_temp)
    )

    st.markdown(
        """
        <div class="weather-card">
            <div class="weather-icon">{}</div>
            <div style="font-size:1.15rem;color:#54718b;">
                {}
            </div>
            <div class="big-temp">
                {}
            </div>
            <div class="small-note">
                {}년 {}월 {}일
            </div>
        </div>
        """.format(
            weather_icon,
            weather_name,
            temp_text,
            today.year,
            today.month,
            today.day
        ),
        unsafe_allow_html=True
    )

with c2:

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "🌡️ 최저 기온",
        "--" if low is None else "{:.1f}℃".format(low)
    )

    m2.metric(
        "🔥 최고 기온",
        "--" if high is None else "{:.1f}℃".format(high)
    )

    m3.metric(
        "☔ 강수확률",
        "--" if pop_now is None else "{:.0f}%".format(pop_now)
    )

    m4, m5, m6 = st.columns(3)

    m4.metric(
        "💧 습도",
        "--" if current_humidity is None
        else "{:.0f}%".format(current_humidity)
    )

    m5.metric(
        "💨 풍속",
        "--" if current_wind is None
        else "{:.1f}m/s".format(current_wind)
    )

    m6.metric(
        "🌧️ 1시간 강수량",
        "--" if current_rain is None
        else "{}mm".format(current_rain)
    )


# ==========================================
# 21. 3일 예보 데이터 정리
# ==========================================

all_day_records = {}

for day in dates:

    all_day_records[day] = [
        (
            "아침",
            find_nearest_record(
                forecast_table, day, 8
            )
        ),
        (
            "정오",
            find_nearest_record(
                forecast_table, day, 13
            )
        ),
        (
            "저녁",
            find_nearest_record(
                forecast_table, day, 19
            )
        )
    ]


# ==========================================
# 22. 날짜별 카드형 예보
# ==========================================

st.markdown("## 📆 오늘부터 3일간 일기예보")

st.caption(
    "각 날짜 카드에서 아침, 정오, 저녁 날씨를 확인해 보세요."
)

for day_index, day in enumerate(dates):

    day_low, day_high = daily_min_max(
        forecast_table, day
    )

    if day_index == 0:
        title = "오늘"
    elif day_index == 1:
        title = "내일"
    else:
        title = "모레"

    with st.container(border=True):

        st.markdown(
            "### {} · {}월 {}일".format(
                title,
                day.month,
                day.day
            )
        )

        if day_low is not None and day_high is not None:

            st.markdown(
                '<span class="pill">최저 {:.1f}℃</span> '
                '<span class="pill">최고 {:.1f}℃</span>'.format(
                    day_low,
                    day_high
                ),
                unsafe_allow_html=True
            )

        cols = st.columns(3)

        for col, (period, values) in zip(
            cols,
            all_day_records[day]
        ):

            with col:

                if values:

                    temp = to_number(
                        values.get("TMP")
                    )

                    name, icon = weather_text(
                        values.get("SKY"),
                        values.get("PTY")
                    )

                    pop = to_number(
                        values.get("POP")
                    )

                    reh = to_number(
                        values.get("REH")
                    )

                    temp_label = (
                        "--℃"
                        if temp is None
                        else "{:.1f}℃".format(temp)
                    )

                    pop_label = (
                        "--"
                        if pop is None
                        else "{:.0f}%".format(pop)
                    )

                    reh_label = (
                        "--"
                        if reh is None
                        else "{:.0f}%".format(reh)
                    )

                    st.markdown(
                        """
                        <div class="slot">
                            <div style="font-weight:750;color:#54718b;">
                                {}
                            </div>
                            <div style="font-size:2rem;margin:4px 0;">
                                {}
                            </div>
                            <div style="font-size:1.35rem;font-weight:800;color:#315b7d;">
                                {}
                            </div>
                            <div style="color:#54718b;">
                                {}
                            </div>
                            <div class="small-note">
                                강수확률 {} · 습도 {}
                            </div>
                        </div>
                        """.format(
                            period,
                            icon,
                            temp_label,
                            name,
                            pop_label,
                            reh_label
                        ),
                        unsafe_allow_html=True
                    )

                else:

                    st.markdown(
                        """
                        <div class="slot">
                            <b>{}</b>
                            <p>예보 자료 없음</p>
                        </div>
                        """.format(period),
                        unsafe_allow_html=True
                    )


# ==========================================
# 23. 옷차림 추천
# ==========================================

st.markdown("## 👕 오늘의 옷차림 추천")

if current_temp is not None:

    st.markdown(
        '<div class="tip">🧥 {}</div>'.format(
            html.escape(
                clothing_tip(
                    current_temp,
                    pop_now
                )
            )
        ),
        unsafe_allow_html=True
    )

else:

    st.info(
        "기온 정보가 없어 옷차림 추천을 표시하기 어려워요."
    )


# ==========================================
# 24. 외출하기 좋은 시간 추천
# ==========================================

st.markdown("## 🚶 외출하기 좋은 시간")

st.write(
    outing_tip(
        all_day_records[today]
    )
)


# ==========================================
# 25. 미세먼지 정보
# ==========================================

st.markdown("## 🌫️ 미세먼지 정보")

if not air_key:

    st.info(
        "미세먼지 정보를 이용하려면 에어코리아 API 인증키가 필요해요. "
        "공공데이터포털에서 에어코리아 실시간 대기오염정보 API를 신청하고 "
        "Secrets에 airkorea_api를 추가해 주세요."
    )

else:

    try:

        air = get_air_quality(
            AIR_SIDO_NAMES[province],
            air_key
        )

        if air:

            a1, a2 = st.columns(2)

            pm10_grade = air_grade(
                air["pm10"], "pm10"
            )

            pm25_grade = air_grade(
                air["pm25"], "pm25"
            )

            a1.metric(
                "미세먼지 PM10",
                "--" if air["pm10"] is None
                else "{} ㎍/㎥".format(air["pm10"]),
                pm10_grade
            )

            a2.metric(
                "초미세먼지 PM2.5",
                "--" if air["pm25"] is None
                else "{} ㎍/㎥".format(air["pm25"]),
                pm25_grade
            )

            st.caption(
                "측정소: {} · 측정시각: {}".format(
                    air["station"],
                    air["time"]
                )
            )

        else:

            st.warning(
                "선택한 시·도의 미세먼지 자료가 없습니다."
            )

    except Exception as e:

        st.warning(
            "미세먼지 정보를 불러오지 못했어요."
        )

        st.caption(str(e))


# ==========================================
# 26. 하단 안내
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#8299ad;
        font-size:.85rem;
    ">
        기상청 단기예보 조회서비스 · 에어코리아 대기오염정보 API 활용<br>
        예보는 발표 시각과 관측 환경에 따라 실제 날씨와 다를 수 있습니다.
    </div>
    """,
    unsafe_allow_html=True
)
