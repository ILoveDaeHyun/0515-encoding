import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import platform
import matplotlib.font_manager as fm
import os

# Korean Font Settings
if platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
elif platform.system() == 'Darwin':
    plt.rc('font', family='AppleGothic')
else:
    plt.rc('font', family='NanumGothic')

plt.rcParams['axes.unicode_minus'] = False

# Read CSV Data
try:
    df = pd.read_csv('gold_price_1y.csv')
except FileNotFoundError:
    print("CSV file not found. Make sure to run the crawler first.")
    exit()

# Preprocess date
# Date format might be YYYY-MM-DD HH:MM:SS or similar
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

# 1. 1년치 순금 살때/팔때 가격 추이 (Line plot)
plt.figure(figsize=(12, 6))
plt.plot(df['date'], df['s_pure'], label='살 때 (순금)', color='#D32F2F', linewidth=2)
plt.plot(df['date'], df['p_pure'], label='팔 때 (순금)', color='#1976D2', linewidth=2)
plt.title('최근 1년 순금 가격 추이 (살 때 vs 팔 때)', fontsize=18, fontweight='bold', pad=15)
plt.xlabel('날짜', fontsize=13)
plt.ylabel('가격 (원 / 3.75g)', fontsize=13)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.gca().yaxis.set_major_formatter(plt.matplotlib.ticker.StrMethodFormatter('{x:,.0f}'))
plt.tight_layout()
plt.savefig('1_gold_pure_trend.png', dpi=300)
plt.close()

# 2. 18K / 14K 팔 때 가격 추이
plt.figure(figsize=(12, 6))
plt.plot(df['date'], df['p_18k'], label='팔 때 (18K)', color='#F57C00', linewidth=2)
plt.plot(df['date'], df['p_14k'], label='팔 때 (14K)', color='#388E3C', linewidth=2)
plt.title('최근 1년 18K 및 14K 매도(팔 때) 가격 추이', fontsize=18, fontweight='bold', pad=15)
plt.xlabel('날짜', fontsize=13)
plt.ylabel('가격 (원 / 3.75g)', fontsize=13)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.gca().yaxis.set_major_formatter(plt.matplotlib.ticker.StrMethodFormatter('{x:,.0f}'))
plt.tight_layout()
plt.savefig('2_gold_18k_14k_trend.png', dpi=300)
plt.close()

# 3. 최근 30일 매매 스프레드 (Box plot or Area chart)
# Use tail 30 items or recent 1 month
df_recent = df.tail(60) # roughly 1 month if 2 updates per day
plt.figure(figsize=(12, 6))
plt.fill_between(df_recent['date'], df_recent['p_pure'], df_recent['s_pure'], color='skyblue', alpha=0.3, label='매매 스프레드 (가격차)')
plt.plot(df_recent['date'], df_recent['s_pure'], color='#D32F2F', label='살 때 (순금)', marker='.', markersize=8)
plt.plot(df_recent['date'], df_recent['p_pure'], color='#1976D2', label='팔 때 (순금)', marker='.', markersize=8)
plt.title('최근 순금 매매가 스프레드 및 상세 추이', fontsize=18, fontweight='bold', pad=15)
plt.xlabel('날짜', fontsize=13)
plt.ylabel('가격 (원 / 3.75g)', fontsize=13)
plt.xticks(rotation=45)
plt.legend(fontsize=12, loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.gca().yaxis.set_major_formatter(plt.matplotlib.ticker.StrMethodFormatter('{x:,.0f}'))
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%m-%d'))
plt.tight_layout()
plt.savefig('3_gold_recent_spread.png', dpi=300)
plt.close()

print("Graphs successfully generated: 1_gold_pure_trend.png, 2_gold_18k_14k_trend.png, 3_gold_recent_spread.png")
