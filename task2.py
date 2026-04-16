import re


def normalize_date(year, month, day):
    """把年月日转换成 YYYY-MM-DD 格式"""
    return f"{int(year):04d}-{int(month):02d}-{int(day):02d}"


def extract_target_security(text):
    """
    提取“标的证券”对应的股票代码
    例如：股票代码：600900.SH
    """
    pattern = r"股票代码[:：]\s*([0-9]{6}\.(?:SH|SZ|BJ))"
    match = re.search(pattern, text, re.IGNORECASE)
    if match:
        return match.group(1)
    return None


def extract_exchange_period(text):
    """
    提取“换股期限”中的两个日期
    例如：
    即 2023 年 6 月 2 日至 2027 年 6 月 1 日止
    返回：
    ['2023-06-02', '2027-06-01']
    """
    # 先限定在“换股期限”这一段附近找，避免误抓全文其他日期
    section_pattern = r"换股期限[:：](.*?)(?:。|\n|$)"
    section_match = re.search(section_pattern, text, re.S)

    search_text = section_match.group(1) if section_match else text

    date_pattern = r"(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日"
    matches = re.findall(date_pattern, search_text)

    if len(matches) >= 2:
        start_date = normalize_date(*matches[0])
        end_date = normalize_date(*matches[1])
        return [start_date, end_date]

    return []


def reg_search(text, regex_list):
    """
    自定义正则匹配函数

    参数：
        text: 待匹配文本
        regex_list: 规则列表，例如：
            [{
                "标的证券": "*自定义*",
                "换股期限": "*自定义*"
            }]

    返回：
        [
            {
                "标的证券": "600900.SH",
                "换股期限": ["2023-06-02", "2027-06-01"]
            }
        ]
    """
    results = []

    for rule_dict in regex_list:
        item_result = {}

        for field_name in rule_dict.keys():
            if field_name == "标的证券":
                item_result[field_name] = extract_target_security(text)

            elif field_name == "换股期限":
                item_result[field_name] = extract_exchange_period(text)

            else:
                # 未定义字段先返回 None，便于后续扩展
                item_result[field_name] = None

        results.append(item_result)

    return results


if __name__ == "__main__":
    text = """
    标的证券：本期发行的证券为可交换为发行人所持中国长江电力股份
    有限公司股票（股票代码：600900.SH，股票简称：长江电力）的可交换公司债
    券。

    换股期限：本期可交换公司债券换股期限自可交换公司债券发行结束
    之日满 12 个月后的第一个交易日起至可交换债券到期日止，即 2023 年 6 月 2
    日至 2027 年 6 月 1 日止。
    """

    regex_list = [{
        "标的证券": "*自定义*",
        "换股期限": "*自定义*"
    }]

    result = reg_search(text, regex_list)
    print(result)