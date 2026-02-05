"""
날씨 모듈 설정
환경변수에서 기본값 로드
"""

import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv가 없어도 동작
    pass


class WeatherConfig:
    """날씨 모듈 설정 클래스"""
    
    # OpenWeatherMap API 키
    OWM_API_KEY = os.getenv("OWM_API_KEY", "")
    
    # 기본 좌표 (부산)
    DEFAULT_LAT = float(os.getenv("WEATHER_LAT", "35.232"))
    DEFAULT_LON = float(os.getenv("WEATHER_LON", "129.084"))
    
    @classmethod
    def get_api_key(cls) -> str:
        """API 키 반환"""
        return cls.OWM_API_KEY
    
    @classmethod
    def get_default_coords(cls) -> tuple:
        """기본 좌표 반환 (lat, lon)"""
        return (cls.DEFAULT_LAT, cls.DEFAULT_LON)
