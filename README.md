# mid-api-test-frame

中台接口自动化测试仓库

## 项目简介

本项目是一个基于 Python 和 pytest 构建的现代化接口自动化测试框架。框架集成了 YAML 数据驱动、JSONPath 数据提取、正则表达式处理、MySQL 数据库操作、Allure 报告生成等多种技术栈。通过模块化的架构设计，提供了完整的 HTTP 接口测试解决方案，支持复杂的测试场景编排、动态参数处理、多维度断言验证等功能。框架采用插件化扩展机制，具备良好的可扩展性和维护性。

**框架特色：**
- 🚀 **零代码测试用例编写**：纯 YAML 文件配置驱动测试
- 🎯 **智能用例选择**：支持模块级和文件级灵活选择，单文件支持逗号分隔多文件执行
- 🔧 **动态项目识别**：自动识别项目结构，新增项目无需修改代码
- 📊 **强大的变量管理**：支持多种变量提取和模板替换，轻松处理复杂的业务场景依赖
- 🎨 **企业级测试报告**：集成 Allure 报告，提供美观直观的测试结果展示和分析
- 🔔 **多渠道通知机制**：支持邮件和钉钉通知，及时获取测试结果反馈
- 🗄️ **数据库断言验证**：直接对数据库进行断言，确保数据一致性和业务逻辑正确性
- 🔄 **完整的测试生命周期**：从测试准备、执行到结果通知的全流程自动化管理

## 环境要求

- Python 3.8+
- MySQL 数据库

## 依赖包

```
Faker==37.4.0
jsonpath==0.82.2
PyMySQL==1.1.1
pytest==7.0.1
PyYAML==6.0.2
Requests==2.32.4
allure-pytest==2.14.3
sshtunnel==0.4.0
```

## 项目结构

```
mid-api-test-frame/
├── commons/                  # 核心功能模块
│   ├── get_case.py          # 用例获取 - 扫描和加载YAML测试用例
│   ├── case.py              # 用例执行 - 执行单个测试用例
│   ├── all_request.py       # 请求处理 - HTTP请求发送
│   ├── assert_result.py     # 断言验证 - 多种断言类型支持
│   ├── var_extract.py       # 变量提取 - 响应数据提取保存
│   ├── template_replace.py  # 模板替换 - 动态变量替换
│   ├── model.py             # 数据模型 - 测试用例数据结构
│   └── project_run_config.py # 项目配置 - 运行配置管理
├── config/                   # 配置文件
│   ├── config.yaml          # 主配置文件
│   └── email_template.html  # 邮件模板
├── datas/                    # 测试数据
│   ├── mid_admin_service/   # 中台管理服务测试用例
│   ├── affiliate_service/   # 联盟服务测试用例
│   ├── email_service/       # 邮件服务测试用例
│   └── market-service/      # 市场服务测试用例
├── testcases/                # 测试执行
│   ├── test_api.py          # 动态API测试主文件
│   ├── _cw_plans.py         # CW Plans专项测试
│   └── _cw_plans_app.py     # CW Plans App测试
├── utils/                    # 工具模块
│   ├── get_configs.py       # 配置读取工具
│   ├── get_project_name.py  # 动态项目名称获取工具
│   ├── db_connect.py        # 数据库连接工具
│   ├── db_utils.py          # 数据库操作工具
│   ├── send_email_utils.py  # 邮件发送工具
│   ├── notification_utils.py # 钉钉通知工具
│   ├── generate_report.py   # 报告生成工具
│   ├── hot_loads.py         # 热加载工具
│   ├── fake_user_generator.py # 假数据生成器
│   ├── clear_files.py       # 文件清理工具
│   └── file_handle.py       # 文件操作工具
├── outputs/                  # 输出目录
│   ├── log/                 # 测试日志
│   ├── reports/             # 测试报告
│   └── temps/               # Allure临时文件
├── conftest.py              # pytest配置和fixtures
├── pytest.ini              # pytest配置文件
├── run.py                   # 测试运行入口
└── extract.yaml             # 变量存储文件
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置文件设置

复制并编辑配置文件：

```yaml
# config/config.yaml
Base_Test_Config:
  Test_Report_Generate: True
  Affiliate_Service: https://your-affiliate-service.com
  Mid_Admin_Service: https://your-mid-admin-service.com
  affiliate_test_user: test@example.com
  affiliate_test_pwd: password
  mid_admin_test_user: admin@example.com
  mid_admin_test_pwd: password

# 测试项目配置
Test_Project:
  # 单文件执行测试（支持多个文件，用逗号分隔）
  single_file:              # 例如: "login,user_info" 或 "api_test"
  # 模块级执行测试
  mid_admin_service: True   # 中台管理服务
  affiliate_service: True   # 联盟服务
  email_service: True       # 邮件服务
  loloyal_service: True     # Loloyal项目
  market-service: True      # 市场服务

# 数据库配置
Database_Config:
  Mid_Database:
    host: localhost
    port: 3306
    user: username
    pwd: password
    database: test_db
  
  # SSH连接数据库示例 - 使用密码认证
  Loloyal_Database:
    ssh_host: your-ssh-host
    ssh_port: 22
    ssh_user: your-ssh-user
    ssh_pwd: your-ssh-password
    db_host: localhost
    db_port: 3306
    db_pwd: your-db-password
    db_name: your-database
  
  # SSH连接数据库示例 - 使用私钥文件认证
  Loloyal_Database_PKey:
    ssh_host: your-ssh-host
    ssh_port: 22
    ssh_user: your-ssh-user
    ssh_pwd: /path/to/your/keyfile.pem  # 私钥文件路径（.pem, .key等）
    db_host: localhost
    db_port: 3306
    db_pwd: your-db-password
    db_name: your-database
```

### 3. 运行测试

#### 基本运行方式

```bash
# 运行所有测试
python run.py

# 或使用pytest直接运行
pytest
```

#### 不同配置模式示例

**模块级运行示例：**
```yaml
# config/config.yaml
Test_Project:
  single_file: 
  mid_admin_service: True
  affiliate_service: True
  email_service: 
  loloyal_service: 
  market-service: 
```

**单文件运行示例：**
```yaml
# config/config.yaml
Test_Project:
  single_file: "login"  # 执行 login.yaml
  mid_admin_service: 
  affiliate_service: 
  email_service: 
  loloyal_service: 
  market-service: 
```

**多文件运行示例：**
```yaml
# config/config.yaml
Test_Project:
  single_file: "login,user_info,api_test"  # 执行多个文件
  mid_admin_service: 
  affiliate_service: 
  email_service: 
  loloyal_service: 
  market-service: 
```
**注意事项：**
- `single_file` 配置与模块级配置互斥，如果启用单文件模式，所有模块级配置必须为空或False
- 多个文件名使用英文逗号分隔，不需要包含`.yaml`后缀
- 文件会在整个`datas/`目录下递归搜索，支持子目录中的文件

### 4. 查看结果

- 测试日志：`outputs/log/mid-framework-api-*.log`
- Allure报告：`outputs/reports/` 

## 核心功能

### 1. YAML驱动的测试用例

测试用例采用YAML格式，支持以下结构：

```yaml
- model: 测试模块名称
  title: 测试用例标题
  skip: false                 # 是否跳过执行
  request:
    method: POST
    url: ${env(Mid_Admin_Service)}/v1/auth/login
    json:
      email: ${env(mid_admin_test_user)}
      code: ${read_extract(email_code)}
  extract:                    # 变量提取
    admin_token: [json, "$.data.access_token", 0]
  validate:                   # 断言验证
    equal:
      - [0, json, "$.code", 0]
      - ["Success", json, "$.msg", 0]
```

### 2. 变量提取和替换

#### 变量提取类型

- `json`: JSONPath提取 - `["json", "$.data.id", 0]`
- `json_all`: 提取所有匹配值 - `["json_all", "$.data[*].id", ""]`
- `text`: 正则表达式提取 - `["text", "\\d+", 0]`
- `text_all`: 正则表达式提取所有 - `["text_all", "\\w+", ""]`
- `status_code`: HTTP状态码提取 - `["status_code"]`
- `headers`: 响应头提取 - `["headers", "Content-Type", 0]`

#### 模板替换函数

- `${env(key)}`: 读取配置文件中的值
- `${read_extract(var)}`: 读取已提取的变量
- `${base64_encode(text)}`: Base64编码
- `${base64_decode(text)}`: Base64解码
- `${user_info(type)}`: 生成假数据(email/name/phone/project)

### 3. 断言验证

支持多种断言类型：

```yaml
validate:
  equal:                      # 相等断言
    - [200, status_code]
    - [0, json, "$.code", 0]
  contains:                   # 包含断言
    - ["success", json, "$.message", 0]
  not_equal:                  # 不等断言
    - [null, json, "$.data", 0]
  not_contains:               # 不包含断言
    - ["error", json, "$.message", 0]
  db_assert:                  # 数据库断言
    - ["数据连接类型", "数据库配置名称", "期望值", "SELECT field FROM table WHERE id = 1"]
    - ["ssh或者general", "Mid_Database", "期望值", "SELECT field FROM table WHERE id = 1"]
```

### 4. 动态测试用例生成

框架提供了智能的测试用例生成机制，支持灵活的用例选择和执行：

#### 用例选择策略

1. **全量执行**：当配置的项目数量等于或超过支持的项目总数时，执行所有测试用例
2. **模块级选择**：根据项目名称匹配`datas/`目录下的对应文件夹
3. **文件级选择**：支持精确指定单个或多个YAML文件

**特点：**
- 🎯 **零配置维护**：新增项目无需修改代码，只需配置文件
- 🔄 **智能识别**：自动识别项目结构，支持嵌套目录
- 📁 **灵活选择**：支持模块级和文件级两种选择模式
- 🚀 **动态生成**：运行时动态生成符合pytest规范的测试方法

### 5. 数据库操作

框架支持MySQL数据库连接和操作，提供常规连接和SSH隧道连接两种方式：

#### 数据库配置

```yaml
# 数据库配置
Database_Config:
  Mid_Database:              # 常规连接配置
    host: localhost
    port: 3306
    user: username
    pwd: password
    database: test_db
  
  Loloyal_Database:          # SSH隧道连接配置 - 密码认证
    ssh_host: your-ssh-host
    ssh_port: 22
    ssh_user: your-ssh-user
    ssh_pwd: your-ssh-password
    db_host: localhost
    db_port: 3306
    db_pwd: your-db-password
    db_name: your-database
  
  Loloyal_Database_PKey:     # SSH隧道连接配置 - 私钥文件认证
    ssh_host: your-ssh-host
    ssh_port: 22
    ssh_user: your-ssh-user
    ssh_pwd: /path/to/your/keyfile.pem  # 私钥文件路径
    db_host: localhost
    db_port: 3306
    db_pwd: your-db-password
    db_name: your-database
```

#### SSH认证方式

框架支持两种SSH认证方式：

1. **密码认证**：`ssh_pwd` 配置为SSH登录密码
2. **私钥文件认证**：`ssh_pwd` 配置为私钥文件路径

**支持的私钥文件格式**：
- `.pem` - PEM格式私钥文件
- `.key` - 通用私钥文件
- `.rsa` - RSA私钥文件
- `.dsa` - DSA私钥文件
- `.ecdsa` - ECDSA私钥文件
- `.ed25519` - Ed25519私钥文件

**自动识别机制**：
- 如果 `ssh_pwd` 值是一个存在的文件路径且具有上述扩展名，框架会自动使用私钥文件认证
- 否则，框架会使用密码认证

#### 数据库断言

在测试用例中可以直接对数据库进行断言验证：

```yaml
validate:
  db_assert:
    - ["ssh", "Loloyal_Database", "期望值", "SELECT field FROM table WHERE id = 1"]
    - ["general", "Mid_Database", "期望值", "SELECT field FROM table WHERE id = 1"]
```

参数说明：
- 第一个参数：连接类型（`ssh` 或 `general`）
- 第二个参数：数据库配置名称
- 第三个参数：期望的查询结果
- 第四个参数：SQL查询语句

### 6. 通知功能

#### 邮件通知

```yaml
SMTP:
  switch: true
  smtp_server: smtp.qq.com
  smtp_port: 465
  sender_email: test@qq.com
  sender_password: password
  recipient_email: [user@example.com]
```

#### 钉钉通知

```yaml
DingTalk_RobotNotice:
  switch: true
  is_at_all: false
  mobile: ["13800138000"]
  webhook_token: "your_webhook_token"
```

## 测试执行流程

- **配置加载**: 读取`config/config.yaml`配置文件
- **项目识别**: 通过`utils/get_project_name.py`动态获取配置的项目名称
- **智能用例选择**: 根据配置智能选择测试用例
  - 模块级：扫描指定项目目录下的所有YAML文件
  - 单文件级：递归搜索指定的单个或多个YAML文件
  - 支持逗号分隔的多文件同时执行
- **动态生成**: 将YAML用例动态生成为pytest测试方法
- **模板替换**: 处理用例中的动态变量和函数调用
- **请求发送**: 发送HTTP请求到目标服务
- **变量提取**: 从响应中提取变量保存到`extract.yaml`
- **断言验证**: 执行各种类型的断言验证
- **结果收集**: 收集测试结果并生成报告
- **通知发送**: 发送邮件和钉钉通知

## 日志和报告

- **日志记录**: 自动记录详细的测试执行日志
- **Allure报告**: 生成美观的测试报告
- **自动清理**: 自动清理历史日志和临时文件

## 许可证

MIT License