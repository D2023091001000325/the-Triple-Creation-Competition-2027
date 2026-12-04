# -*- coding: utf-8 -*-
"""
生涯规划罗盘：年级适龄分割（8月16日分割）
小学关模考关路径，强基/军警校/留学三路径
"""
def get_grade_range(grade):
    """按2026-2027学年年龄范围交叉校验"""
    ranges = {
        '初一': [2013, 2014], '初二': [2012, 2013], '初三': [2011, 2012],
        '高一': [2010, 2011], '高二': [2009, 2010], '高三应届': [2008, 2009],
        '高三复读': [2005, 2008], '大一': [2004, 2008],
    }
    return ranges.get(grade)

def verify_grade(birth_year, grade):
    """年级与出生日期互证"""
    r = get_grade_range(grade)
    if not r:
        return True, ''
    if birth_year < r[0]:
        return False, '年龄偏小，可能存在跳级情况'
    elif birth_year > r[1]:
        return False, '年龄偏大，可能存在留级情况'
    return True, '年级与出生日期匹配'

def get_paths(grade):
    """按年级返回可用路径"""
    if grade in ['初一', '初二', '初三']:
        return ['普通高考']
    elif grade in ['高一', '高二']:
        return ['强基计划', '普通高考', '留学', '军警校', '空乘',
                '飞行员·海军招飞', '飞行员·空军招飞', '飞行员·民航招飞', '尾部超级高中生']
    elif grade in ['高三应届', '高三复读']:
        return ['强基计划', '普通高考', '留学', '军警校', '空乘',
                '飞行员·海军招飞', '飞行员·空军招飞', '飞行员·民航招飞', '尾部超级高中生']
    return []
