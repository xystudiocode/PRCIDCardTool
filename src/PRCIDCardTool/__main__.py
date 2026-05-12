import argparse
import PRCIDCardTool

def main():
    parser = argparse.ArgumentParser(description=f'PRCIDCardTool - {PRCIDCardTool.__version__}')
    subparsers = parser.add_subparsers(dest='command')
    
    check_parser = subparsers.add_parser('check', help='检查身份证校验码正确')
    check_parser.add_argument('id_card_number', type=str, help='身份证号码')
    
    gen_checkcode_parser = subparsers.add_parser('generate_check_code', help='生成身份证校验码')
    gen_checkcode_parser.add_argument('id_card_number_first_17', type=str, help='身份证号码前17位')
    gen_checkcode_parser.add_argument('--mode', type=str, choices=['all', 'tail'], default='all', help='生成校验码的方式')
    
    args = parser.parse_args()
    
    if args.command == 'check':
        result = PRCIDCardTool.check_id_card(args.id_card_number)
        if result:
            print('身份证校验码正确')
        else:
            print('身份证校验码错误')
    elif args.command == 'generate_check_code':
        if args.mode == 'all':
            mode = PRCIDCardTool.GeneraterMode.ALL
        elif args.mode == 'tail':
            mode = PRCIDCardTool.GeneraterMode.ONLY_CHECK
        else:
            print('Invalid generate check code mode')
            exit(1)
        check_code = PRCIDCardTool.generate_check_number(args.id_card_number_first_17, mode)
        print(check_code)

if __name__ == '__main__':
    main()