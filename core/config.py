# core/config.py


from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DB_USER: str
    DB_PASS: str
    DB_HOST: str
    DB_PORT: int
    DB_NAME: str

    SECRET_KEY: str
    ALGHORITM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    @property
    def DATABASE_URL(self):
        return (
            f"postgresql+psycopg2://{self.DB_USER}:{self.DB_PASS}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )
    
    @property
    def DATABASE_URL_ASYNC(self):
        return(
            f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )
        
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

assert settings.model_dump() == {
    "DB_USER": "postgres",
    "DB_PASS": "postgres",
    "DB_HOST": "localhost",
    "DB_PORT": 5432,
    "DB_NAME": "tasker_db", 
    "SECRET_KEY": "Ag7MssM7MfCFoQxnDTIqtuBzT74upOR2DM+LHhjJsFL8r/2Kh3ORI6oBAj2QS1wSYouvoMkRJih3hqLwXP8I3OCVww5+O4rbkVkrAJyBLaVbwoHflX/RrnZkIO6bu4FFIpRF6wyqPWBIN2Ltg4y3ZXnXtT+E5wK2R+lml8YsFtQcVwFWkdRSTb6R8+2cIOpZJwdUqCBEfF6OlmTUooPUtb/VnlN9ov4s8r1ocG7veBxMdh+O+H5aa+q9ef+6+VFg",
    "ALGHORITM": "HS256",
    "ACCESS_TOKEN_EXPIRE_MINUTES": 360
}