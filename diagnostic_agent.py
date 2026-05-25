import json
import logging
from typing import Dict, Any

class DiagnosticReasoningAgent:
    def __init__(self, llm_client, threshold_config):
        self.llm = llm_client
        self.thresholds = threshold_config
        logging.basicConfig(level=logging.INFO)

    def analyze_manufacturing_anomaly(self, torque_data: Dict[str, Any], quality_metrics: Dict[str, float]) -> str:
        """
        基于实时力矩数据和 BIS/3MIS 指标进行根本原因分析
        """
        # 1. 检查指标是否超标
        bis_score = quality_metrics.get("BIS", 0)
        if bis_score > self.thresholds.get("BIS_LIMIT", 600):
            logging.warning(f"BIS 报警: 当前值 {bis_score} 超过阈值 {self.thresholds['BIS_LIMIT']} PPM")
            
            # 2. 构建长链推理 Prompt
            prompt = self._build_rca_prompt(torque_data, quality_metrics)
            
            # 3. 调用 LLM 进行深度诊断
            diagnosis_result = self.llm.predict(prompt)
            
            # 4. 自动触发改进流程
            self._trigger_scar_process(diagnosis_result)
            return diagnosis_result
            
        return "质量指标处于正常控制范围内，无需发起改进。"

    def _build_rca_prompt(self, torque_data, metrics):
        return f"""
        作为质量工程专家，请对以下发动机产线异常数据进行根本原因分析(RCA)。
        当前质量指标：{json.dumps(metrics)}
        近期拧紧力矩异常记录：{json.dumps(torque_data)}
        
        请输出：
        1. 潜在的失效模式 (Failure Mode)
        2. 根本原因推导过程
        3. 建议的纠正与预防措施 (CAR)
        """

    def _trigger_scar_process(self, diagnosis):
        # 模拟调用 OA/QMS 系统接口生成单据
        logging.info("已根据诊断结果自动在 QMS 系统中抓取并生成 SCAR 草稿...")
        # 实际开发中这里会是 requests.post(url, data)
        pass

# 使用示例
# agent = DiagnosticReasoningAgent(llm_client, {"BIS_LIMIT": 600})
# result = agent.analyze_manufacturing_anomaly(torque_data, current_metrics)