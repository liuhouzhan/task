# 开发工程师测试题

## 项目说明
本项目包含两个编程题：

### 1. 债券数据抓取
从中国货币网获取 Treasury Bond（2023）数据，并保存为 CSV 文件。

实现步骤：
- 分析网页接口（BondMarketInfoListEN）
- 使用 requests 模拟 POST 请求
- 处理分页数据
- 提取指定字段：
  - ISIN
  - Bond Code
  - Issuer
  - Bond Type
  - Issue Date
  - Latest Rating
- 使用 pandas 保存 CSV

运行：
```bash
python task1.py