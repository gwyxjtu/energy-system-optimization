# LLM API调用封装

原项目ChickenPlan4LLM提供了完整的OpenAI API调用封装，支持重试、流式输出、续写等功能。

## 核心函数

### call_openai() - 非流式调用

```python
def call_openai(
    client: OpenAI,
    system_prompt: str,
    user_prompt: str,
    model: str = "ep-20250215204507-wgzht",
    max_response_tokens: int = 16384,
    max_tokens: int = 65536,
    temperature: float = 0.5,
    max_retries: int = 4,
) -> str:
    """
    调用OpenAI API，支持：
    - 自动重试（指数退避）
    - 长文本续写（超过max_tokens时自动继续）
    - 代码块提取（自动去除```json和```python标记）
    - 推理模型适配（o1/o3系列使用max_completion_tokens）
    """
```

**关键特性**：
1. **重试机制**: 针对连接错误、超时、429/5xx错误自动重试
2. **续写机制**: 当response达到max_response_tokens时，自动发送"请继续"获取剩余内容
3. **代码提取**: 自动提取```json或```python代码块
4. **推理模型支持**: o1/o3系列自动使用max_completion_tokens

### call_openai_stream() - 流式输出

```python
def call_openai_stream(
    client: OpenAI,
    system_prompt: Optional[str] = None,
    user_prompt: Optional[str] = None,
    model: str = "Pro/deepseek-ai/DeepSeek-R1",
    last_messages: Optional[list] = None,
    last_response: Optional[str] = None,
    max_response_tokens: int = 16383,
    temperature: float = 0.5,
    stream_include_usage: bool = False,
) -> tuple:
    """
    流式调用OpenAI API
    返回: (completion_generator, messages)
    """
```

**续写用法**：
```python
# 首次调用
completion, messages = call_openai_stream(client, system_prompt, user_prompt)

# 续写
completion2, messages2 = call_openai_stream(
    client, 
    last_messages=messages, 
    last_response=previous_response
)
```

### extract_code_block() - 代码块提取

```python
def extract_code_block(llm_output: str, solver_name: str) -> str:
    """
    从LLM输出中提取代码块
    支持格式：
    - <python>...</python>
    - ```python...```
    
    提取后自动插入结果打印语句
    """
```

### insert_print() - 插入打印语句

```python
def insert_print(code: str, solver_name: str) -> str:
    """
    在model.optimize()后插入打印语句
    支持gurobi和copt求解器
    """
```

## 完整调用流程

```python
from openai import OpenAI

# 1. 初始化客户端
client = OpenAI(
    api_key="your-api-key",
    base_url="https://your-gateway/v1"
)

# 2. 调用LLM生成JSON描述
system_prompt = "你是一个优化专家..."
user_prompt = "请根据以下需求生成JSON描述..."

json_response = call_openai(
    client=client,
    system_prompt=system_prompt,
    user_prompt=user_prompt,
    model="gpt-4-turbo",
    temperature=0.0
)

# 3. 解析JSON
import json
json_data = json.loads(json_response)

# 4. 调用LLM生成代码
code_prompt = f"请根据以下参数生成Gurobi代码：\n{json.dumps(json_data)}"
code_response = call_openai(
    client=client,
    system_prompt="你是一个专业程序员...",
    user_prompt=code_prompt
)

# 5. 提取代码
code = extract_code_block(code_response, "gurobi")

# 6. 执行代码
exec(code)
```

## 错误处理

### 可重试错误
- `APIConnectionError`: 连接错误
- `APITimeoutError`: 超时
- `RateLimitError`: 429限流
- `APIStatusError`: 5xx服务端错误、408/425

### 重试策略
```python
wait = min(30.0, 1.5 * (2 ** (attempt - 1))) + random.uniform(0, 0.5)
```
- 最大重试次数: 4次
- 等待时间: 指数退避，最大30秒
- 随机抖动: 0-0.5秒

## Token计算

```python
def count_tokens(text: str, model: str = "gpt-4-turbo") -> int:
    """计算文本的token数量"""
    encoding = tiktoken.encoding_for_model(model)
    tokens = encoding.encode(text)
    return len(tokens)
```

## 配置文件

```json
{
    "openai_api_key": "your-api-key",
    "openai_base_url": "https://your-gateway/v1",
    "timeout": 180,
    "max_retries": 3
}
```
