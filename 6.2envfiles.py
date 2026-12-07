#实际项目不会把配置写在环境变量里，而是放在 .env 文件中：

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env_example_1",   # 指定 .env 文件路径
        env_file_encoding="utf-8",
        case_sensitive=False,  # 环境变量不区分大小写
    )


    database_url: str = "sqlite:///./dev.db"
    api_key: str
    debug: bool = False
    port: int = 8000
    allowed_origins: list[str] = ["http://localhost:3000"]

settings = Settings()
print(settings)
# 自动从 .env 文件读取配置


"""
优先级（从高到低）：
1. 构造函数直接传参     Settings(debug=True)         → 最高优先级
2. 系统环境变量         export DEBUG=true             → 覆盖 .env
3. .env 文件           DEBUG=true                    → 覆盖默认值
4. 字段默认值           debug: bool = False           → 最低优先级
"""

"""
最佳实践：.env 文件加入 .gitignore（不提交到 Git），提供一个 .env.example 作为模板。CI/CD 环境用系统环境变量覆盖 .env 的值。
"""