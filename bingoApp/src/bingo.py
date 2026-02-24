"""
ビンゴゲームの数字抽選アプリケーション
Pygame を使用して、ランダムに数字を抽選して画面に表示します。

キー操作:
  - スペースキー: 数字を抽選して表示
  - 上キー: 数字を抽選して表示（別の処理）
  - ESC: アプリケーションを終了
"""

import random
import sys
import pygame
from pygame.locals import KEYDOWN, K_ESCAPE, K_SPACE, K_UP

# Pygame の初期化
pygame.init()

# ウィンドウサイズの設定
x, y = 1000, 700

# フォント設定：日本語対応フォント
try:
    # macOS のシステムフォントを使用
    font = pygame.font.Font("/System/Library/Fonts/Hiragino Sans GB.ttc", 300)
    font2 = pygame.font.Font("/System/Library/Fonts/Hiragino Sans GB.ttc", 50)
    font_small = pygame.font.Font("/System/Library/Fonts/Hiragino Sans GB.ttc", 30)
except:
    # フォントが見つからない場合はデフォルトを使用
    font = pygame.font.Font(None, 300)
    font2 = pygame.font.Font(None, 50)
    font_small = pygame.font.Font(None, 30)

# ウィンドウの生成
sur = pygame.display.set_mode((x, y))

# FPS（フレームレート）を管理するクロック
fps = pygame.time.Clock()

# ウィンドウのタイトル設定
pygame.display.set_caption("ビンゴやろうぜ")

# 抽選済みの数字を保存するリスト
called_numbers = list()

# 一時停止状態を管理するフラグ
paused = False
paused_number = None


def display_random_number(sur, nums):
    """
    ランダムに数字を選んで画面に表示する関数（リストには追加しない）
    
    Args:
        sur: Pygame のサーフェス（画面）
        nums: 抽選対象の数字リスト
    
    Returns:
        int: 表示された数字
    """
    # 未抽選の数字をフィルタリング
    available_nums = [num for num in nums if num not in called_numbers]
    
    # 全て抽選済みの場合は全数字から選ぶ
    if not available_nums:
        available_nums = nums
    
    random.seed()
    # リストからランダムに1つ選ぶ
    num = random.choice(available_nums)
    
    # 数字をテキストに変換
    text = font.render(str(num), True, (255, 255, 255))
    # 画面の上寄りに描画
    sur.blit(text, [x / 2 - 100, y / 2 - 200])
    
    return num


def select_number(nums):
    """
    ランダムに数字を選んで called_numbers に追加する関数
    
    Args:
        nums: 抽選対象の数字リスト
    
    Returns:
        int: 選択された数字、または None（全て抽選済みの場合）
    """
    global called_numbers
    
    # 未抽選の数字をフィルタリング
    available_nums = [num for num in nums if num not in called_numbers]
    
    # 全て抽選済みの場合は None を返す
    if not available_nums:
        return None
    
    random.seed()
    # リストからランダムに1つ選ぶ
    num = random.choice(available_nums)
    
    # 抽選済みリストに追加
    called_numbers.append(num)
    
    return num


def callchange_number(sur, nums):
    """
    数字を表示する関数
    
    Args:
        sur: Pygame のサーフェス（画面）
        nums: 抽選対象の数字リスト
    """
    # 表示のみ（called_numbers には追加しない）
    display_random_number(sur, nums)


def display_called_numbers(sur, font_size=30):
    """
    抽選済みの数字一覧を画面下部に表示する関数
    
    Args:
        sur: Pygame のサーフェス（画面）
        font_size: フォントサイズ
    """
    # 抽選済み数字を「,」で区切って文字列化
    if called_numbers:
        sorted_nums = sorted(called_numbers)
        # 1行に10個の数字を表示し、複数行に分割
        lines = []
        for i in range(0, len(sorted_nums), 10):
            chunk = sorted_nums[i:i+10]
            line = ", ".join([str(num) for num in chunk])
            lines.append(line)
    else:
        lines = ["(未抽選)"]
    
    # テキストを複数行で描画
    y_offset = y - 60 - (len(lines) - 1) * 35  # 複数行の場合は上から描画
    for line in lines:
        text = font_small.render(f"Called: {line}" if line == lines[0] else line, True, (200, 200, 200))
        sur.blit(text, [20, y_offset])
        y_offset += 35


def mainloop(nums):
    """
    メインループ：キー入力を受け取り、ゲームを実行する
    
    Args:
        nums: 抽選対象の数字リスト
    """
    global called_numbers, paused, paused_number
    
    # 無限ループでゲームを実行
    while True:
        # 画面を黒色で塗りつぶす
        sur.fill((0, 0, 0))

        # タイトルテキストを描画
        text2 = font2.render("Next Number is ...", True, (255, 255, 255))
        sur.blit(text2, [20, 30])
        
        # 抽選済み数字を表示
        display_called_numbers(sur)
        
        # 抽選状況を表示（上部右側）
        progress_text = font2.render(f"{len(called_numbers)}/{len(nums)}", True, (100, 255, 100))
        sur.blit(progress_text, [x - 150, 30])
        
        # キー入力イベントを処理
        for event in pygame.event.get():
            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    # ESC キーで終了
                    pygame.quit()
                    sys.exit()
                elif event.key == K_SPACE or event.key == K_UP:
                    # 一時停止/再開のトグル
                    if paused:
                        # 再開：今表示されている数字をcalledに追加
                        if paused_number is not None:
                            # 既に called_numbers に追加されている可能性があるので確認
                            if paused_number not in called_numbers:
                                called_numbers.append(paused_number)
                        paused = False
                        paused_number = None
                    else:
                        # 一時停止：現在表示されている数字を記録
                        paused = True
        
        # 一時停止中は固定表示、そうでなければ流し表示
        if paused and paused_number is not None:
            # 一時停止中は選択済み数字を緑で表示
            text = font.render(str(paused_number), True, (0, 255, 0))
            sur.blit(text, [x / 2 - 100, y / 2 - 200])
        else:
            # 毎フレーム表示用の数字を表示（白色で表示）
            paused_number = display_random_number(sur, nums)
        
        # 画面を更新
        pygame.display.flip()
        
        # FPS を 30 に設定（30フレーム/秒）
        fps.tick(30)


def getnum():
    """
    抽選対象の数字リストを生成する関数
    
    Returns:
        list: 2～75 の数字リスト
    """
    numlist = list(range(2, 76))
    return numlist


def main():
    """
    メイン処理：数字リストを取得してゲームを開始する
    """
    numlist = getnum()
    mainloop(numlist)


# スクリプトが直接実行される場合のエントリーポイント
if __name__ == "__main__":
    main()