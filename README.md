# api-test

接口自动化测试练习项目，面向 Agent 工具调用测试的前置训练。

## 被测系统
jsonplaceholder (https://jsonplaceholder.typicode.com)

## 运行
pip install -r requirements.txt
pytest -v

## 当前覆盖
- /posts/1 正常路径（状态码 → 结构 → 字段三层断言）
- /posts/999 404 异常路径
- /posts/1 重复读取稳定性（repeatable，非写幂等）
- /users/1 验证 fixture 不绑定资源类型
- BASE_URL 可通过环境变量覆盖

## 设计说明
- path 传完整相对路径，fixture 不绑定 /posts/
- timeout 做成参数，为超时异常用例预留
- 已知问题：404 用例只断状态码，无法区分“资源不存在”和“BASE_URL 配错”，后续补错误响应结构断言