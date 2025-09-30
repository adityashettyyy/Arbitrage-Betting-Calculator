def check_arbitrage(odds, total_stake=100):
    if any(o <= 1 for o in odds):
        print("All odds must be greater than 1.")
        return


    inv_sum = sum(1 / o for o in odds)

    print(f"\nOdds: {odds}")
    print(f"Inverse sum: {inv_sum:.4f}")

    if inv_sum < 1:
        print("\nArbitrage exists!")
        stakes = [(total_stake * (1 / o) / inv_sum) for o in odds]

        print(f"\nStake distribution for ₹{total_stake}:")
        for i, stake in enumerate(stakes, 1):
            print(f" - Outcome {i}: ₹{stake:.2f}")

        returns = [stakes[i] * odds[i] for i in range(len(odds))]
        guaranteed_return = returns[0]
        profit = guaranteed_return - total_stake
        profit_percent = (profit / total_stake) * 100

        print(f"\nGuaranteed return: ₹{guaranteed_return:.2f}")
        print(f"Guaranteed profit: ₹{profit:.2f} ({profit_percent:.2f}%)")
    else:
        print("\nNo arbitrage. Bookmaker margin prevents profit.")

try:
    odds_input = input("Enter odds (separated by space): ")
    odds = [float(o) for o in odds_input.strip().split()]

    if len(odds) < 2:
        print("Please enter at least two odds to check for arbitrage.")
    else:
        stake_input = input("Enter total stake (default is ₹100): ").strip()
        total_stake = float(stake_input) if stake_input else 100.0
        check_arbitrage(odds, total_stake)

except ValueError:
    print("Invalid input. Please enter valid numbers.")
    