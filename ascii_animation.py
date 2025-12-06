"""
ASCIIアニメーション - 動くキャラクター
初心者でも理解しやすい簡単なアニメーション
"""
import time
import os

def clear_screen():
    """画面をクリアする（OSに応じて）"""
    os.system('clear' if os.name != 'nt' else 'cls')

def rocket_launch():
    """ロケット打ち上げアニメーション"""
    
    # カウントダウン
    for i in range(5, 0, -1):
        clear_screen()
        print("\n" * 10)
        print(f"        打ち上げまで: {i}")
        print("\n" * 10)
        time.sleep(1)
    
    # ロケット発射
    rocket_frames = [
        """
        
        
        
        
        
        
              /\\
             /  \\
            |    |
            | 🚀 |
            |    |
           /|    |\\
          / |____| \\
         /___/  \\___\\
            /  \\
           |____|
        """,
        """
        
        
        
        
              /\\
             /  \\
            |    |
            | 🚀 |
            |    |
           /|    |\\
          / |____| \\
         /___/  \\___\\
            /  \\
           |____|
         ~~~🔥~~~
        """,
        """
        
        
              /\\
             /  \\
            |    |
            | 🚀 |
            |    |
           /|    |\\
          / |____| \\
         /___/  \\___\\
            /  \\
           |____|
         ~~~🔥~~~
         ~~~🔥~~~
        """,
        """
              /\\
             /  \\
            |    |
            | 🚀 |
            |    |
           /|    |\\
          / |____| \\
         /___/  \\___\\
            /  \\
           |____|
         ~~~🔥~~~
         ~~~🔥~~~
         ~~~🔥~~~
        """
    ]
    
    # アニメーション表示
    for _ in range(3):
        for frame in rocket_frames:
            clear_screen()
            print(frame)
            time.sleep(0.3)
    
    # 最終メッセージ
    clear_screen()
    print("\n" * 5)
    print("        ✨ 打ち上げ成功！ ✨")
    print("\n" * 5)

def wave_animation():
    """波のアニメーション"""
    waves = [
        "～～～～～～～～～～",
        " ～～～～～～～～～～",
        "  ～～～～～～～～～～",
        "   ～～～～～～～～～～",
        "    ～～～～～～～～～～",
    ]
    
    print("\n海のアニメーション:")
    for _ in range(10):
        for wave in waves:
            print(f"\r{wave} 🌊", end='', flush=True)
            time.sleep(0.1)
    print()

def main_menu():
    """メインメニュー"""
    print("=" * 50)
    print("  ASCIIアニメーション デモ")
    print("=" * 50)
    print("\n1. ロケット打ち上げ")
    print("2. 波のアニメーション")
    print("3. 両方を実行")
    print("\n選択してください (1-3): ", end='')
    
    choice = input()
    
    if choice == '1':
        rocket_launch()
    elif choice == '2':
        wave_animation()
    elif choice == '3':
        rocket_launch()
        time.sleep(2)
        wave_animation()
    else:
        print("無効な選択です")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n終了しました")
