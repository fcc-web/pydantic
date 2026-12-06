# Pydantic V2 完全指南 (学习与示例代码库)

本项目是基于 **Pydantic V2** 的学习与实践代码库，涵盖了从基础模型定义、字段校验到自定义验证器的核心用法。通过编号的 Python 脚本，循序渐进地演示了 Pydantic 在数据验证和序列化方面的强大功能。

## 📖 项目背景

正如参考文章标题所示（*为什么需要 Pydantic — 从一个线上 bug 说起*），在开发 API 或处理外部数据时，类型安全至关重要。Pydantic 利用 Python 的类型提示（Type Hints）提供了强大的运行时数据验证功能，能够有效防止因数据结构错误导致的线上故障。

## 📂 目录结构

本项目包含以下核心演示文件：

*   **`2.1BaseModel.py`**
    *   演示 `BaseModel` 的基本用法：定义模型、实例化、属性访问以及模型转字典/JSON。
*   **`2.2Field_Type.py`**
    *   演示 Pydantic 中 `Field` 的用法：为字段添加元数据、默认值、别名、以及数值约束（如 `gt`, `lt`, `max_length` 等）。
*   **`2.3Optional_field.py`**
    *   演示可选字段的处理：如何使用 `Optional` 和默认值 `None` 来定义非必填字段。
*   **`2.4Nested_model.py`**
    *   演示嵌套模型：如何在一个模型中引用另一个模型，处理复杂的层级数据结构。
*   **`3.1field_validator.py`**
    *   演示字段级验证器：使用 `@field_validator` 对特定字段进行自定义校验逻辑（如格式化、特定值检查）。
*   **`3.2model_validator.py`**
    *   演示模型级验证器：使用 `@model_validator` 进行跨字段验证（例如：验证结束时间必须晚于开始时间）。
*   **`3.3baw.py`**
    *   演示 Before / After Validator（baw）的用法：在字段验证之前或之后插入自定义处理逻辑，常用于数据清洗、格式统一等预处理场景。
*   **`3.4Reusable_validator.py`**
    *   演示可复用验证器：如何定义 `Annotated` 类型或通用验证函数，以便在多个模型中共享校验逻辑，减少代码重复。
*   **`README.md`**：项目说明文件。

## 🛠️ 环境要求

*   Python 3.8+
*   Pydantic V2

## 🚀 快速开始

### 1. 创建并激活虚拟环境

```bash
# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2. 安装依赖

在激活虚拟环境后，直接安装 `requirements.txt` 中列出的依赖：

```bash
pip install -r requirements.txt
```

### 3. 运行示例

你可以直接运行任意脚本文件来查看演示效果：

```bash
python 2.1BaseModel.py
python 3.1field_validator.py
```

## 📦 依赖管理（维护者）

如果项目依赖发生变化，维护者可在激活虚拟环境后重新生成依赖文件：

```bash
pip freeze > requirements.txt
```

> 注意：`pip freeze` 会导出当前虚拟环境中所有已安装的包。请确保在 `.venv` 激活状态下执行，避免混入全局环境的无关包。

## 📚 参考文献

1. Pydantic 官方文档. *Pydantic V2 Documentation*. https://docs.pydantic.dev/latest/
2. LeeJersey. *Pydantic V2 完全指南*. https://leejersey.github.io/python/Pydantic%20V2%20%E5%AE%8C%E5%85%A8%E6%8C%87%E5%8D%97