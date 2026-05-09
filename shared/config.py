import os
from pydantic_settings import BaseSettings
from pydantic import Field

#这是整个项目的"设置中心"。所有服务启动时都会读这个文件获取配置。

class Settings(BaseSettings):
   # ---- 项目基本信息 ----
    PROJECT_NAME: str = "VDTS 医疗健康智能体平台"
    VERSION: str = "0.1.0"
    DEBUG: bool = True  # True=开发模式（详细日志），False=生产模式

    # ---- 数据库 ----
    # sqlite+aiosqlite 表示用 SQLite 数据库 + 异步驱动
    # ///./vdts.db 表示数据库文件在当前目录下的 vdts.db
    # SQLite 是文件数据库，不需要安装 MySQL/PostgreSQL
    DATABASE_URL: str = "sqlite+aiosqlite:///./vdts.db"

    # Redis 是内存缓存，用于消息队列和缓存
    # 开发环境可以不装 Redis，大部分功能不依赖它
    REDIS_URL: str = "redis://localhost:6379/0"

    # ---- LLM（大模型）----
    # Field() 是 pydantic 的字段定义函数
    # default=默认值, validation_alias=从环境变量中读取时用哪个名字
    # 意思是：如果环境变量 OPENAI_API_KEY 存在，就用它覆盖默认值 "sk-xxx"
    LLM_API_KEY: str = Field(default="sk-xxx", validation_alias="OPENAI_API_KEY")
    LLM_BASE_URL: str = Field(default="https://api.openai.com/v1", validation_alias="OPENAI_BASE_URL")
    LLM_MODEL: str = "gpt-4o-mini"        # 对话模型
    EMBEDDING_MODEL: str = "text-embedding-3-small"  # 向量化模型（用于语义搜索）

    # ---- 向量数据库 ----
    # ChromaDB 存储"向量"（把文字变成数字后的结果）
    # 用于 RAG（检索增强生成）——先搜相关知识，再喂给 LLM
    CHROMA_PERSIST_DIR: str = "./chroma_data"

    # ---- 知识图谱 ----
    # Neo4j 是图数据库，存药物-疾病-症状之间的关系网络
    # 开发环境可以不装，项目也内置了基于 NetworkX 的内存图
    NEO4J_URI: str = "bolt://localhost:7687"
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str = "password"

    # ---- 服务端口（9 个微服务各占一个端口）----
    API_GATEWAY_PORT: int = 8000       # API 网关（总入口）
    AGENT_ENGINE_PORT: int = 8001      # 调度引擎（意图识别）
    MEDICATION_AGENT_PORT: int = 8002  # 用药助手
    DATA_COLLECTION_PORT: int = 8003   # 数据采集
    INTERVENTION_AGENT_PORT: int = 8004 # 健康干预
    EFFICACY_AGENT_PORT: int = 8005    # 疗效评估
    RAG_SERVICE_PORT: int = 8006       # 医学知识检索
    KG_SERVICE_PORT: int = 8007        # 知识图谱
    RL_OPTIMIZER_PORT: int = 8008      # 强化学习优化器

    # ---- 安全 ----
    JWT_SECRET: str = "vdts-jwt-secret-dev"  # JWT 签名密钥（生产环境要改！）
    JWT_ALGORITHM: str = "HS256"             # 签名算法
    JWT_EXPIRE_MINUTES: int = 60             # 令牌有效期（分钟）

    # ---- pydantic 配置 ----
    # model_config 告诉 Settings 从哪里读配置
    # env_file: 从 .env 文件读取
    # env_file_encoding: 文件编码
    # extra: "allow" 表示允许 .env 中有未在这里定义的额外字段（不会报错）
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "allow"}


# ============================================================
# 全局单例（Singleton）
# 这一行创建了一个 Settings 实例，赋值给模块级变量 settings
# 之后项目中任何地方 from shared.config import settings 都用的是同一个对象
# 这就是"单例模式"——全局唯一实例
# ============================================================
settings = Settings()