import pandas as pd


def main():
    df = pd.read_csv("data/sample.csv")
    print("=== Data Loaded ===")
    print(df)
    print(f"\nShape: {df.shape}")
    print(f"\nBasic Stats:\n{df.describe()}")


if __name__ == "__main__":
    main()
