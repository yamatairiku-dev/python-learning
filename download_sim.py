"""
ダウンロードシミュレーター
プログレスバーとカラー出力で視覚的に面白いプログラム
"""
import time
import random

def show_progress_bar(current, total, bar_length=50):
    """プログレスバーを表示する関数"""
    percent = current / total
    filled = int(bar_length * percent)
    bar = '█' * filled + '░' * (bar_length - filled)
    print(f'\r[{bar}] {percent*100:.1f}% ({current}/{total}MB)', end='', flush=True)

def download_simulator():
    """ファイルダウンロードをシミュレートする"""
    print("=" * 60)
    print("  ファイルダウンロード シミュレーター")
    print("=" * 60)
    print()
    
    files = [
        ("python_tutorial.pdf", 45),
        ("data_analysis.csv", 23),
        ("machine_learning.zip", 128),
        ("web_scraping.py", 5)
    ]
    
    for filename, size in files:
        print(f"\n📥 ダウンロード中: {filename}")
        downloaded = 0
        
        while downloaded < size:
            # ランダムな速度でダウンロード
            chunk = random.randint(1, 5)
            downloaded = min(downloaded + chunk, size)
            show_progress_bar(downloaded, size)
            time.sleep(0.1)
        
        print(f"\n✅ 完了: {filename}")
    
    print("\n" + "=" * 60)
    print("  すべてのダウンロードが完了しました！")
    print("=" * 60)

if __name__ == "__main__":
    try:
        download_simulator()
    except KeyboardInterrupt:
        print("\n\n❌ ダウンロードが中断されました")
