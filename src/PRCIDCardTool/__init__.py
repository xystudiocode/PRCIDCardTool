'''
生成和校验中国居民身份证
'''
from enum import Enum

WEIGHT_FACTOR = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]  # 权重因子
CHECK_CODE_FACTOR = ['1', '0', 'X', '9', '8', '7', '6', '5', '4', '3', '2']  # 校验码因子

__version__ = '0.1.1'

class GeneraterMode(Enum):
    '''
    生成身份证号码模式
    
    :param ALL: 第一种模式，生成完整18位身份证号码
    :param ONLY_CHECK: 第二种模式，仅生成校验码
    '''
    ALL = 1
    ONLY_CHECK = 2

def check_id_card(id_card_number:str):
    '''
    校验身份证号码是否合法
    
    :param id_card_number: 身份证号码，请传入字符串，内容为完整的身份证号码
    '''
    id_card_number = id_card_number.upper()  # 转换为大写
    id_card_number_list = list(id_card_number)  # 转换为列表
    if len(id_card_number_list) != 18:  # 长度不等于18
        raise ValueError('身份证号码长度不等于18')
    id_card_number_first_17 = id_card_number_list[:17]  # 前17位
    check_code = id_card_number_list[-1]  # 最后一位
    
    if generate_check_number(id_card_number_first_17, mode=GeneraterMode.ONLY_CHECK) != check_code:  # 校验码不匹配
        return False
    return True
    
def generate_check_number(id_card_number_first_17:str, mode:GeneraterMode=GeneraterMode.ALL):
    '''
    根据前17位生成校验号码
    
    :param id_card_number_first_17: 前17位的身份证号码，请传入字符串，内容为前17位的身份证号码
    '''
    if len(id_card_number_first_17) != 17:  # 长度不等于17
        raise ValueError('身份证号码长度不等于17')

    id_number_list = map(int, list(id_card_number_first_17))  # 转换为列表
    check_number = CHECK_CODE_FACTOR[sum(a * b for a, b in zip(id_number_list, WEIGHT_FACTOR)) % 11]
    
    return id_card_number_first_17 + check_number if mode == GeneraterMode.ALL else check_number