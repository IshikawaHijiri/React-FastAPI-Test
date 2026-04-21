from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # mode
    production: bool

    # BD
    database_url: str
    database_url_direct: str

    # JWT
    jwt_secret_key: str
    jwt_algorithm: str
    access_token_expire_minutes: int

    #  Cookie
    cookie_domain: str | None = None

    @property
    def cookie_secure(self) -> bool:
        return self.production

    @property
    def cookie_samesite(self) -> str:
        # 将来クロスドメインになるなら None
        return "strict" if self.production else "lax"
    

    model_config = SettingsConfigDict(
        #env_file=".env", .envファイルなどで環境変数を設定する場合はこれを使う
        # 今回はOSにあらかじめ環境変数がある前提(docker-compose.yaml+.envで設定)

        extra="ignore",
    )


settings = Settings()