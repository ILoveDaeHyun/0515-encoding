import urllib.request
import json
import datetime
import csv

def get_gold_price_1y():
    url = 'https://koreagoldx.co.kr/api/price/chart/list'
    
    # Calculate dates for 1 year range
    end_date = datetime.datetime.now()
    start_date = end_date - datetime.timedelta(days=365)
    
    dataDateStart = start_date.strftime('%Y.%m.%d')
    dataDateEnd = end_date.strftime('%Y.%m.%d')
    
    payload = {
        "srchDt": "1Y",
        "type": "Au",
        "dataDateStart": dataDateStart,
        "dataDateEnd": dataDateEnd
    }
    
    data = json.dumps(payload).encode('utf-8')
    
    req = urllib.request.Request(
        url, 
        data=data, 
        headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Content-Type': 'application/json; charset=utf-8',
            'Accept': 'application/json'
        },
        method='POST'
    )
    
    print(f"Requesting 1-year data from {dataDateStart} to {dataDateEnd}...")
    
    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode('utf-8'))
            return result.get('list', [])
    except Exception as e:
        print("Error fetching data:", e)
        return []

def save_to_csv(data, filename="gold_price_1y.csv"):
    if not data:
        print("No data to save.")
        return
        
    # Define CSV headers based on the API response structure
    headers = [
        'date',     # 고시날짜
        's_pure',   # 내가 살 때 (순금)
        'p_pure',   # 내가 팔 때 (순금)
        'p_18k',    # 내가 팔 때 (18K)
        'p_14k'     # 내가 팔 때 (14K)
    ]
    
    try:
        with open(filename, mode='w', encoding='utf-8-sig', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=headers, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(data)
        print(f"Successfully saved {len(data)} records to {filename}")
    except Exception as e:
        print("Error saving to CSV:", e)

if __name__ == '__main__':
    price_data = get_gold_price_1y()
    
    if price_data:
        # Show sample data
        print("\n[Latest 5 records]")
        for item in price_data[:5]:
            print(f"Date: {item.get('date')}, Buy (Pure): {item.get('s_pure')}, Sell (Pure): {item.get('p_pure')}")
        
        # Save to CSV
        save_to_csv(price_data)
