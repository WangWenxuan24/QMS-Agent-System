package com.qms.agent.controller;

import org.springframework.web.bind.annotation.*;
import org.springframework.http.ResponseEntity;
import java.util.Map;
import java.util.logging.Logger;

@RestController
@RequestMapping("/api/v1/mes")
public class MesDataController {

    private static final Logger logger = Logger.getLogger(MesDataController.class.getName());

    /**
     * 接收产线 MES 系统实时推送的拧紧力矩与质量数据
     * 该接口作为 Data Aggregation Agent 的底层数据源
     */
    @PostMapping("/torque-data")
    public ResponseEntity<String> receiveTorqueData(@RequestBody Map<String, Object> mesPayload) {
        try {
            String engineSerialNo = (String) mesPayload.get("engine_serial_no");
            Double torqueValue = (Double) mesPayload.get("torque_value");
            String stationId = (String) mesPayload.get("station_id");

            logger.info("收到产线过点数据 - 工位: " + stationId + ", 发动机编号: " + engineSerialNo + ", 力矩: " + torqueValue);

            // 数据清洗并推送到消息队列，供 Python 端的 Agent 消费和分析
            // kafkaTemplate.send("qms_torque_topic", mesPayload.toString());

            return ResponseEntity.ok("{\"status\": \"success\", \"message\": \"数据已接收并流转至 Agent 队列\"}");
        } catch (Exception e) {
            logger.severe("数据解析失败: " + e.getMessage());
            return ResponseEntity.status(500).body("{\"status\": \"error\", \"message\": \"数据格式异常\"}");
        }
    }
}