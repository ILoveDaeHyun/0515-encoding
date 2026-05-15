import urllib.request
import urllib.parse
import json
import re
from datetime import datetime

def get_jaun_lunch(date=None):
    """
    자운고등학교의 급식 정보를 나이스 교육정보 개방포털에서 가져오는 함수
    """
    if date is None:
        date = datetime.now().strftime("%Y%m%d")
        
    # 자운고등학교 학교 코드 및 교육청 코드
    ATPT_OFCDC_SC_CODE = 'B10' # 서울특별시교육청
    SD_SCHUL_CODE = '7010703' # 자운고등학교
    
    url = "https://open.neis.go.kr/hub/mealServiceDietInfo"
    params = {
        'Type': 'json',
        'ATPT_OFCDC_SC_CODE': ATPT_OFCDC_SC_CODE,
        'SD_SCHUL_CODE': SD_SCHUL_CODE,
        'MLSV_YMD': date
    }
    
    query_string = urllib.parse.urlencode(params)
    request_url = f"{url}?{query_string}"
    
    try:
        req = urllib.request.Request(request_url)
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode('utf-8'))
            
        if 'mealServiceDietInfo' in data:
            row_data = data['mealServiceDietInfo'][1]['row']
            for meal in row_data:
                meal_type = meal.get('MMEAL_SC_NM', '알 수 없음') # 조식, 중식, 석식
                menu_str = meal.get('DDISH_NM', '')
                
                # HTML 태그 제거 및 줄바꿈 처리
                menu_clean = re.sub(r'<br/>', '\n', menu_str)
                # 알레르기 유발 식품 정보 숫자 (예: 1.2.3.) 제거
                menu_clean = re.sub(r'[0-9\.]+', '', menu_clean).replace('*', '').strip()
                
                cal_info = meal.get('CAL_INFO', '정보 없음')
                
                print(f"\n[{date[:4]}년 {date[4:6]}월 {date[6:8]}일 - {meal_type}]")
                print("-" * 30)
                # 불필요한 공백 제거 후 출력
                clean_lines = [line.strip() for line in menu_clean.split('\n') if line.strip()]
                for line in clean_lines:
                    print(line)
                print("-" * 30)
                print(f"칼로리: {cal_info}\n")
        else:
            print(f"\n[안내] {date[:4]}년 {date[4:6]}월 {date[6:8]}일의 급식 정보가 없거나 쉬는 날입니다.\n")
            
    except Exception as e:
        print(f"API 요청 중 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    import sys
    print("=" * 40)
    print("      자운고등학교 급식 알리미")
    print("=" * 40)
    
    # 터미널에서 실행 시 날짜(YYYYMMDD)를 인자로 받을 수 있음
    if len(sys.argv) > 1:
        target_date = sys.argv[1]
    else:
        target_date = datetime.now().strftime("%Y%m%d")
        
    get_jaun_lunch(target_date)
