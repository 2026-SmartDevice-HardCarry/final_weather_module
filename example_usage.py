"""
Weather Module 사용 예제
"""

# 방법 1: 직접 API 키와 좌표 지정
from weather_module import get_weather, make_weather_briefing

# 날씨 조회 (서울)
weather = get_weather(
    api_key="YOUR_API_KEY_HERE",  # OpenWeatherMap API 키
    lat=37.5665,                   # 서울 위도
    lon=126.9780                   # 서울 경도
)

if weather["ok"]:
    print(f"현재 기온: {weather['temp']}°C")
    print(f"체감 온도: {weather['feels_like']}°C")
    print(f"습도: {weather['humidity']}%")
    print(f"날씨: {weather['weather_desc']}")
    print(f"강수확률: {int(weather['precip_prob'] * 100)}%")
    print(f"비 오는 중: {weather['is_rain']}")
    print(f"눈 오는 중: {weather['is_snow']}")
    
    # 브리핑 메시지 생성
    briefing = make_weather_briefing(weather)
    print(f"\n요약: {briefing['summary']}")
    print("행동 지침:")
    for point in briefing["action_points"]:
        print(f"  - {point}")
else:
    print(f"에러: {weather.get('error')}")


# 방법 2: 환경변수에서 설정 로드
# .env 파일에 OWM_API_KEY, WEATHER_LAT, WEATHER_LON 설정 필요
"""
from weather_module import get_weather, make_weather_briefing, WeatherConfig

api_key = WeatherConfig.get_api_key()
lat, lon = WeatherConfig.get_default_coords()

weather = get_weather(api_key, lat, lon)
"""
