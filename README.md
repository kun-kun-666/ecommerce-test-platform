# 电商系统全链路自动化测试平台

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![pytest](https://img.shields.io/badge/pytest-8.2+-green.svg)
![Selenium](https://img.shields.io/badge/selenium-4.22+-orange.svg)
![Allure](https://img.shields.io/badge/allure-report-red.svg)
![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-blueviolet.svg)

## 项目简介

本项目是一个基于 **Page Object 设计模式** 的电商系统全链路自动化测试平台，覆盖单元测试、API测试和UI自动化测试，旨在提供一套完整、可维护、可扩展的自动化测试解决方案。

## 技术栈

| 分类 | 技术 | 版本 |
| :--- | :--- | :--- |
| 编程语言 | Python | 3.11+ |
| 测试框架 | pytest | 8.2+ |
| UI自动化 | Selenium | 4.22+ |
| 浏览器驱动 | webdriver-manager | 4.0+ |
| API测试 | requests | 2.32+ |
| 测试报告 | Allure | 2.13+ |
| 测试报告 | pytest-html | 4.0+ |
| 数据驱动 | PyYAML | 6.0+ |
| 数据生成 | Faker | 22.0+ |

## 项目架构

```
ecommerce-test-platform/
├── tests/                 # 测试用例目录
│   ├── test_login.py      # 登录模块测试
│   ├── test_cart.py       # 购物车模块测试
│   ├── test_checkout.py   # 结账流程测试
│   ├── test_api.py        # API接口测试
│   └── test_unit.py       # 单元测试
├── pages/                 # Page Object层
│   ├── base_page.py       # 基础页面对象
│   ├── login_page.py      # 登录页面
│   ├── home_page.py       # 首页
│   ├── cart_page.py       # 购物车页面
│   └── checkout_page.py   # 结账页面
├── utils/                 # 工具类
│   ├── logger.py          # 日志工具
│   ├── api_client.py      # API请求封装
│   └── excel_reader.py    # 数据读取工具
├── data/                  # 测试数据
│   ├── test_data.json     # JSON格式测试数据
│   └── test_users.csv     # CSV格式测试数据
├── config/                # 配置文件
├── reports/               # 测试报告
├── screenshots/           # 截图目录
├── pytest.ini             # pytest配置
├── conftest.py            # pytest fixtures
├── requirements.txt       # 依赖声明
└── .github/workflows/     # CI/CD配置
    └── test.yml           # GitHub Actions流水线
```

## 功能特性

### 测试覆盖范围

1. **单元测试** (`test_unit.py`)
   - 计算器功能测试
   - 参数化测试用例
   - 异常处理测试

2. **API测试** (`test_api.py`)
   - HTTP GET/POST请求测试
   - 状态码验证
   - 请求头测试

3. **UI自动化测试**
   - **登录模块** (`test_login.py`)
     - 成功登录
     - 无效凭据登录
     - 锁定用户登录
   - **购物车模块** (`test_cart.py`)
     - 添加商品到购物车
     - 添加多个商品
     - 从购物车移除商品
   - **结账流程** (`test_checkout.py`)
     - 完整结账流程
     - 必填字段验证

### 核心设计模式

- **Page Object Pattern**: 将页面元素和操作封装为独立对象，提高代码复用性和可维护性
- **Fixture模式**: 通过conftest.py实现测试环境的统一管理和共享
- **数据驱动**: 支持JSON和CSV格式的测试数据，实现测试用例与数据分离

### 测试报告

- **HTML报告**: 生成美观的HTML测试报告，包含测试结果、截图和日志
- **Allure报告**: 生成专业的Allure测试报告，支持可视化展示和历史趋势分析

### CI/CD集成

- **GitHub Actions**: 配置自动化测试流水线，支持代码提交和PR触发测试
- **多环境支持**: 支持在Linux/macOS/Windows环境下运行测试

## 快速开始

### 环境要求

- Python 3.11+
- Chrome浏览器
- Git

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/your-username/ecommerce-test-platform.git
cd ecommerce-test-platform
```

2. **创建虚拟环境**
```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

### 运行测试

1. **运行所有测试**
```bash
python -m pytest
```

2. **运行指定测试文件**
```bash
python -m pytest tests/test_login.py -v
```

3. **运行标记测试**
```bash
python -m pytest -m smoke  # 运行冒烟测试
python -m pytest -m api    # 运行API测试
python -m pytest -m ui     # 运行UI测试
```

4. **生成HTML报告**
```bash
python -m pytest --html=reports/report.html --self-contained-html
```

5. **生成Allure报告**
```bash
python -m pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

## 测试用例统计

| 模块 | 测试用例数 | 类型 |
| :--- | :--- | :--- |
| 登录模块 | 4 | UI |
| 购物车模块 | 3 | UI |
| 结账流程 | 4 | UI |
| API测试 | 4 | API |
| 单元测试 | 6 | 单元 |
| **总计** | **21** | - |

## 项目亮点

1. **完整的测试体系**: 覆盖单元测试、API测试和UI自动化测试，实现全链路测试
2. **Page Object设计**: 采用行业标准的Page Object模式，代码结构清晰
3. **数据驱动测试**: 支持JSON和CSV格式的测试数据，便于测试用例扩展
4. **自动化测试报告**: 集成Allure和HTML报告，测试结果可视化
5. **CI/CD集成**: 配置GitHub Actions，实现持续集成和持续测试
6. **日志记录**: 完整的日志记录系统，便于问题排查
7. **失败截图**: 测试失败自动截图，方便定位问题

## 在简历中的描述

> **项目经验**: 电商系统全链路自动化测试平台 | 个人项目
> 
> - 基于Page Object设计模式，独立设计并实现了完整的电商系统自动化测试框架
> - 使用pytest框架编写了21个测试用例，覆盖登录、购物车、结账等核心业务流程
> - 集成Allure测试报告，实现测试结果可视化和历史趋势分析
> - 配置GitHub Actions CI/CD流水线，实现代码提交自动触发测试
> - 使用数据驱动测试方法，将测试数据与测试用例分离，提高测试效率

## License

MIT License

## 联系方式

- 邮箱: your-email@example.com
- GitHub: https://github.com/your-username