import confspec
import msgspec


class Config(msgspec.Struct):
    session_cookie: str | None = None


config = confspec.load("config.toml", cls=Config)
