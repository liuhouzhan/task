import requests
import pandas as pd


def fetch_page(page_no):
    url = "https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondMarketInfoListEN"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://www.chinamoney.com.cn/english/bdInfo/",
        "Origin": "https://www.chinamoney.com.cn",
        "X-Requested-With": "XMLHttpRequest"
    }

    data = {
        "pageNo": page_no,
        "pageSize": 15,
        "isin": "",
        "bondCode": "",
        "issueEnty": "",
        "bondType": "100001",   # Treasury Bond
        "couponType": "",
        "issueYear": "2023",    # 2023年
        "rtngShrt": "",
        "bondSpclPrjctVrty": ""
    }

    response = requests.post(url, headers=headers, data=data, timeout=15)
    response.raise_for_status()
    return response.json()


def main():
    all_rows = []

    # 先拿第一页，获取总页数
    first_page = fetch_page(1)
    page_total = first_page["data"]["pageTotal"]

    # 处理第一页
    for item in first_page["data"]["resultList"]:
        all_rows.append({
            "ISIN": item.get("isin"),
            "Bond Code": item.get("bondCode"),
            "Issuer": item.get("entyFullName"),
            "Bond Type": item.get("bondType"),
            "Issue Date": item.get("issueStartDate"),
            "Latest Rating": item.get("debtRtng")
        })

    # 处理剩余页
    for page in range(2, page_total + 1):
        print(f"正在抓第 {page} 页...")
        page_data = fetch_page(page)

        for item in page_data["data"]["resultList"]:
            all_rows.append({
                "ISIN": item.get("isin"),
                "Bond Code": item.get("bondCode"),
                "Issuer": item.get("entyFullName"),
                "Bond Type": item.get("bondType"),
                "Issue Date": item.get("issueStartDate"),
                "Latest Rating": item.get("debtRtng")
            })

    # 保存 CSV
    df = pd.DataFrame(all_rows)
    df.to_csv("treasury_bond_2023.csv", index=False, encoding="utf-8-sig")

    print("完成！共获取数据：", len(df))


if __name__ == "__main__":
    main()