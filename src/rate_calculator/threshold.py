# -*- coding: utf-8 -*-
"""
双阈值防错：±10%（实时）/ ±25%（兜底）
工程推导链：
  美元现汇买卖价差法定≤中间价1%、现钞≤4%
  正常牌价偏离中间价约±2%
  10% = 正常2% + 8个百分点缓冲避免误报
  25% = 10%录入容忍 + 15%极端年度波动空间
"""
def get_threshold(api_mode):
    """根据抓取模式返回阈值"""
    return 10 if api_mode == '实时中间价' else 25

def check_deviation(bank_rate, ref_rate, api_mode='实时中间价'):
    """判断偏离是否在阈值内"""
    threshold = get_threshold(api_mode)
    deviation = abs(bank_rate - ref_rate) / ref_rate * 100
    if deviation <= threshold:
        return 'green', deviation, threshold
    else:
        return 'red', deviation, threshold

def get_color_label(status):
    return {'green': '✅ 牌价合理', 'yellow': '⚠ 偏离临界', 'red': '⚠ 牌价偏离过大'}[status]
