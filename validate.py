"""
加权求和取模算法 (Weighted Sum Modulo Algorithm)

算法特点：
1. 权重序列：[2, 7, 6, 5, 4, 3, 2, 7, 6, 5, 4, 3, 2] - 重复模式
2. 模数：加权和 % 11
3. 校验位计算：(11 - 模数) % 10
"""

def validate(id_number):
    """
    使用加权求和取模算法验证完整号码
    
    参数:
        id_number: 14位身份证号码
    
    返回:
        bool: 校验是否通过
    """
    if not isinstance(id_number, str) or len(id_number) != 14:
        return False

    # 特点1: 权重序列 [2, 7, 6, 5, 4, 3, 2] 的重复模式
    weights = [2, 7, 6, 5, 4, 3, 2, 7, 6, 5, 4, 3, 2]   

    # 步骤1和2: 加权求和
    weighted_sum = sum([int(digit) * weight for digit, weight in zip(id_number[:13], weights)])
    
    # 特点2: 对 11 取模
    remainder = weighted_sum % 11
    
    # 特点3: 校验位计算 (11 - 余数) % 10
    check_digit = (11 - remainder) % 10

    
    return int(id_number[13]) == check_digit

def test():
    test = '''
    27010200202071
    29003212104378
    28909091300595
    30301011901837
    27811011500153
    29105182601913
    28909091300595
    26207310100121
    30108070201836
    27510120200771
    '''
    ids = [line.strip() for line in test.strip().split("\n")]
    for id_number in ids:
        result = validate(id_number)
        print(f"身份证号码 {id_number}: {'有效' if result else '无效'}")


if __name__ == "__main__":
    # 测试数据
    test()