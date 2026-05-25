# Smart QMS Agent System (智能制造全面质量管理系统)

本项目是一个基于大语言模型（LLM）与多 Agent 协同架构的智能制造质量管理系统（QMS）。旨在解决传统汽车动力产线中质量数据孤岛、异常响应慢及流程繁琐等问题。

## 核心特性
* **Data Aggregation Agent (数据汇聚)**：无缝对接底层的 MES、ERP 系统，实时采集发动机装配线的关键过点信息与拧紧力矩数据。
* **Diagnostic Reasoning Agent (诊断推理)**：基于预设的 3MIS、BIS 质量指标阈值，利用长链推理对制造异常进行根本原因分析 (RCA)，并自动触发 CAR/SCAR 流程。
* **Report Generation Agent (报告生成)**：结合 PQC 数据与历史客诉，自动输出结构化的 7S 质量分析报告。

## 技术栈
* **AI/Agent 框架**: Python, LangChain, PyTorch
* **后端接口对接**: Java (Spring Boot) 
* **前端展示**: Vue.js

## 模块结构
* `/agents` - 多 Agent 核心逻辑与提示词工程
* `/api_gateway` - 负责与外部 MES/SRM 系统的接口交互
* `/utils` - 数据清洗与格式化工具