import random


def main() -> None:
    secret = random.randint(1, 100)
    attempts = 0

    print("1〜100の間の数字を当ててください。")

    while True:
        raw = input("数字を入力: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("整数を入力してください。")
            continue

        if not 1 <= guess <= 100:
            print("1〜100の範囲で入力してください。")
            continue

        attempts += 1

        if guess == secret:
            print(f"正解です！試行回数は {attempts} 回でした。")
            break
        if guess < secret:
            print("もっと大きい")
        else:
            print("もっと小さい")


if __name__ == "__main__":
    main()
