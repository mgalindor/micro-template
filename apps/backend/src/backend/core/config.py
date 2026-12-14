from typing import Literal, Self

from pydantic import BaseModel, Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# Esquemas planos de Postgres que hay que adaptar al driver asíncrono.
_PLAIN_POSTGRES_SCHEMES = ("postgres://", "postgresql://")


class DatabaseConfig(BaseModel):
    name: str = Field(default="metrics", description="Nombre de la base de datos")
    user: str = Field(default="metrics", description="Usuario de la base de datos")
    password: str = Field(
        default="pa55word", description="Password de la base de datos"
    )
    host: str = Field(default="localhost", description="Host de la base de datos")
    port: int = Field(default=5432, description="Puerto de la base de datos")
    driver: str = Field(
        default="postgresql+asyncpg", description="Driver de SQLAlchemy a utilizar"
    )
    echo: bool = Field(default=False, description="Loguea las queries SQL en consola")
    pool_size: int = Field(
        default=10,
        description="Número de conexiones a mantener abiertas dentro del pool",
    )
    max_overflow: int = Field(
        default=20, description="Conexiones que se pueden abrir por encima de pool_size"
    )
    pool_recycle: int = Field(
        default=3600,
        description="Segundos tras los cuales el pool recicla una conexión",
    )
    pool_pre_ping: bool = Field(
        default=True,
        description="Verifica que la conexión siga viva antes de entregarla desde el pool",
    )
    pool_timeout: int = Field(
        default=30,
        description="Segundos de espera antes de fallar al pedir una conexión del pool",
    )
    isolation_level: Literal[
        "AUTOCOMMIT",
        "READ COMMITTED",
        "READ UNCOMMITTED",
        "REPEATABLE READ",
        "SERIALIZABLE",
    ] = Field(
        default="READ COMMITTED",
        description="Nivel de aislamiento de las transacciones",
    )
    url_override: str | None = Field(
        default=None,
        description="URL de conexión completa; si está presente, ignora host/port/user/password/name",
    )

    @property
    def url(self) -> str:
        if self.url_override is None:
            return f"{self.driver}://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"
        # Las plataformas inyectan la URL con el esquema plano (postgresql://)
        # y el motor asíncrono necesita el driver (postgresql+asyncpg://).
        for scheme in _PLAIN_POSTGRES_SCHEMES:
            if self.url_override.startswith(scheme):
                return f"{self.driver}://{self.url_override[len(scheme) :]}"
        return self.url_override


class LoggingConfig(BaseModel):
    level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO", description="Nivel de logging (structlog/logging)"
    )


class JWTConfig(BaseModel):
    secret_key: str = Field(
        default="change-me", description="Clave secreta usada para firmar los JWT"
    )
    algorithm: str = Field(
        default="HS256", description="Algoritmo de firma usado para los JWT"
    )
    access_token_expire_minutes: int = Field(
        default=30, description="Minutos de vigencia del access token"
    )


class AdminBootstrapConfig(BaseModel):
    username: str = Field(
        default="admin", description="Username del usuario admin por defecto"
    )
    password_hash: str = Field(
        default="",
        description="Hash bcrypt (no texto plano) de la password del admin por defecto",
    )


class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env.local",
        env_prefix="app_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    name: str = Field(
        default="metrics-colelctor", description="Nombre de la aplicación"
    )
    mode: Literal["dev", "prod", "test"] = Field(
        default="dev", description="Modo de ejecución de la aplicación"
    )
    run_migrations_on_startup: bool = Field(
        default=True,
        description="Aplica las migraciones de Alembic (upgrade head) al iniciar la app. "
        "Desactivar en despliegues con múltiples réplicas concurrentes.",
    )
    db: DatabaseConfig = Field(default_factory=DatabaseConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)
    jwt: JWTConfig = Field(default_factory=JWTConfig)
    admin: AdminBootstrapConfig = Field(default_factory=AdminBootstrapConfig)
    # Nombre sin prefijo a propósito: es la variable que inyectan Railway y otras
    # plataformas al conectar un Postgres. Se lee aquí porque un modelo anidado
    # solo recibe las variables con su prefijo (APP_DB__*).
    database_url: str | None = Field(
        default=None,
        validation_alias="DATABASE_URL",
        description="URL de conexión completa; tiene prioridad sobre APP_DB__*",
    )

    @model_validator(mode="after")
    def _prefer_database_url(self) -> Self:
        if self.database_url is not None:
            self.db = self.db.model_copy(update={"url_override": self.database_url})
        return self


settings = AppConfig()
