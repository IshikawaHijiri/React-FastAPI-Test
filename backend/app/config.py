from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    database_url_direct: str

    model_config = SettingsConfigDict(
        #env_file=".env", .envファイルなどで環境変数を設定する場合はこれを使う
        # 今回はOSにあらかじめ環境変数がある前提(docker-compose.yaml+.envで設定)

        extra="ignore",
    )


settings = Settings()