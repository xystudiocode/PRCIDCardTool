## 免责声明
本软件不会偷窃、盗用、窃取您的个人信息，也不会上传您的个人信息到任何服务器。仅供计算校验码使用
# PRCIDCardTool
这是一个用于计算和校验中华人民共和国居民身份证校验码的工具。

## 功能
- 计算身份证校验码
- 校验身份证校验码
- 生成身份证号码（仅供计算显示，不会生成真实身份证）

## 用法
### 安装
```bash
pip install PRCIDCardTool
```

### 使用

代码：
```python
import PRCIDCardTool

# 校验身份证校验码
check_id_card(your_id)

# 生成身份证校验码
generate_check_number(your_id_first_17) # 前17位生成
```

命令行：
```
usage: PRCIDCardTool [-h] {check,generate_check_code} ...

PRCIDCardTool

positional arguments:
  {check,generate_check_code}
    check               检查身份证校验码正确
    generate_check_code
                        生成身份证校验码

options:
  -h, --help            show this help message and exit
```

cli:
根据提示输入数字使用