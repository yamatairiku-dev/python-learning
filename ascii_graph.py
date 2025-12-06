"""
ASCIIグラフ描画
データをターミナルで視覚化する
"""
import random
import time

def draw_bar_chart(data, title="グラフ"):
    """棒グラフを描画する"""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)
    
    max_value = max(data.values())
    scale = 40 / max_value  # 最大40文字の長さに正規化
    
    for label, value in data.items():
        bar_length = int(value * scale)
        bar = '█' * bar_length
        print(f"{label:15} | {bar} {value}")
    
    print("=" * 60)

def animated_bar_chart():
    """アニメーション付き棒グラフ"""
    print("\n📊 リアルタイムデータ可視化デモ")
    print("売上データをリアルタイムで更新...")
    time.sleep(1)
    
    products = {
        "商品A": 0,
        "商品B": 0,
        "商品C": 0,
        "商品D": 0,
        "商品E": 0
    }
    
    # データを段階的に更新
    for step in range(10):
        # ランダムにデータを増やす
        for product in products:
            products[product] += random.randint(5, 15)
        
        # 画面をクリアして再描画
        print("\033[2J\033[H")  # ANSI escape code for clear screen
        print(f"\n更新回数: {step + 1}/10")
        draw_bar_chart(products, "📈 商品別売上グラフ")
        time.sleep(0.5)
    
    print("\n✅ データ収集完了！")

def create_histogram(numbers, bins=10):
    """数値のヒストグラムを作成"""
    min_val = min(numbers)
    max_val = max(numbers)
    range_val = max_val - min_val
    bin_width = range_val / bins
    
    # ビンにデータを分類
    histogram = [0] * bins
    for num in numbers:
        bin_index = min(int((num - min_val) / bin_width), bins - 1)
        histogram[bin_index] += 1
    
    # ヒストグラムを描画
    print("\n" + "=" * 60)
    print("  📊 データ分布ヒストグラム")
    print("=" * 60)
    
    max_count = max(histogram)
    scale = 30 / max_count if max_count > 0 else 1
    
    for i, count in enumerate(histogram):
        start = min_val + i * bin_width
        end = start + bin_width
        bar = '▓' * int(count * scale)
        print(f"{start:6.1f}-{end:6.1f} | {bar} ({count})")
    
    print("=" * 60)
    print(f"データ数: {len(numbers)}, 平均: {sum(numbers)/len(numbers):.2f}")

def main():
    """メインプログラム"""
    print("\n" + "=" * 60)
    print("  ASCIIグラフ描画デモ")
    print("=" * 60)
    print("\n1. 静的棒グラフ")
    print("2. アニメーション棒グラフ")
    print("3. ヒストグラム")
    print("\n選択してください (1-3): ", end='')
    
    choice = input()
    
    if choice == '1':
        data = {
            "東京": 1398,
            "大阪": 883,
            "名古屋": 232,
            "札幌": 197,
            "福岡": 159
        }
        draw_bar_chart(data, "都市別人口 (万人)")
    
    elif choice == '2':
        animated_bar_chart()
    
    elif choice == '3':
        # ランダムなデータを生成
        print("\nランダムデータを生成中...")
        numbers = [random.gauss(100, 20) for _ in range(200)]
        time.sleep(1)
        create_histogram(numbers)
    
    else:
        print("無効な選択です")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n終了しました")
