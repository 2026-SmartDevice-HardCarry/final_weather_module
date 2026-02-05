# Weather Module

다른 프로젝트에서 재사용 가능한 날씨 API 모듈입니다.

## 설치

1. `weather_module` 폴더를 프로젝트에 복사
2. 의존성 설치:
   ```bash
   pip install -r weather_module/requirements.txt
   ```

## 사용법

### 기본 사용

```python
from weather_module import get_weather, make_weather_briefing

# 날씨 조회
weather = get_weather(
    api_key="YOUR_API_KEY",
    lat=37.5665,  # 서울
    lon=126.9780
)

if weather["ok"]:
    print(f"기온: {weather['temp']}°C")
    print(f"비: {weather['is_rain']}, 눈: {weather['is_snow']}")
    
    # 브리핑 메시지
    briefing = make_weather_briefing(weather)
    for msg in briefing["action_points"]:
        print(msg)
```

### 환경변수 사용

`.env` 파일 생성:
```
OWM_API_KEY=your_api_key_here
WEATHER_LAT=37.5665
WEATHER_LON=126.9780
```

```python
from weather_module import get_weather, WeatherConfig

api_key = WeatherConfig.get_api_key()
lat, lon = WeatherConfig.get_default_coords()
weather = get_weather(api_key, lat, lon)
```

## 반환 데이터

| 필드 | 타입 | 설명 |
|------|------|------|
| ok | bool | 성공 여부 |
| temp | float | 현재 기온 (°C) |
| feels_like | float | 체감 온도 (°C) |
| humidity | int | 습도 (%) |
| wind | float | 풍속 (m/s) |
| precip_prob | float | 강수확률 (0.0~1.0) |
| is_rain | bool | 비 오는 중 |
| is_snow | bool | 눈 오는 중 |
| weather_desc | str | 날씨 설명 (한글) |

## API 키 발급

[OpenWeatherMap](https://openweathermap.org/api)에서 무료 API 키 발급 가능
