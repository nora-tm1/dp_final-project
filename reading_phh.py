import tomllib
from pathlib import Path

import pandas as pd


def main():
    pluribus = read_pluribus()
    #df, avg = calculate_pluribus_avg(pluribus)
    #print(df[['players', 'winnings', 'pluribus_winnings']].tail(20))
    print(avg(pluribus))
    # df['pluribus_winnings'].hist(bins=200)
    # plt.show()



def read_phh(filename):
    with open(filename, "rb") as f:
        raw = tomllib.load(f)
        pokergames = pd.DataFrame([raw])

    return pokergames

def read_phhs(filename):
    with open(filename, "rb") as f:
        raw = tomllib.load(f)
        pokergames = pd.DataFrame.from_dict(raw, orient="index")

    return pokergames

def phhs_to_csv(filename, csv_name):
    df = read_phhs(filename)
    csv_file = df.to_csv(csv_name)

    return csv_file

def read_pluribus():
    rows = []

    for file in Path(r"C:\Users\lilli\Programming\SP\final_project\pluribus").rglob("*.phh"):
        with open(file, "rb") as f:
            rows.append(tomllib.load(f))

    df = pd.DataFrame(rows)
    df['winnings'] = df.apply(
        lambda row: [b - a for a, b in zip(row['starting_stacks'], row['finishing_stacks'])],
        axis=1)

    return df

def calculate_pluribus_avg(df):
    winnings = []

    # extra row with only the winnings of pluribus
    for i, row in df.iterrows():
        for player_number, player in enumerate(df.iloc[i, df.columns.get_loc('players')]):
            if player == "Pluribus":
                winnings.append(df['winnings'][i][player_number])
                break

    df['pluribus_winnings'] = winnings

    # mean of money pluribus made/lost
    avg = df['pluribus_winnings'].mean()

    # for a better evaluation i need to calculate pluribus' performance with AIVAT (taking card luck out of the equation)

    return df, avg

def avg(df, player = "Pluribus"):
    def game_result(row):
        if player not in row["players"]:
            return float("nan")
        return row["winnings"][row["players"].index(player)]
    return df.apply(game_result, axis=1).mean()


if __name__ == "__main__":
    main()
