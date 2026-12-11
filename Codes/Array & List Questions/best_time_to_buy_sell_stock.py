def max_profit(prices: list[int]) -> int:
    # Best Time to Buy & Sell Stock: Buy on one day, sell on a future day for max profit.
    # Track the lowest price seen so far (`min_price`), and at each day check
    # what profit we'd make if we sold today (`price - min_price`).
    min_price = float("inf")
    best_profit = 0

    for price in prices:
        if price < min_price:
            min_price = price  # Found a cheaper day to buy
        else:
            best_profit = max(best_profit, price - min_price)

    return best_profit
    # Time Complexity: O(n) -> Single pass through `prices`.
    # Space Complexity: O(1) -> Only two scalar variables.


print(max_profit([7, 1, 5, 3, 6, 4]))  # 5 (buy at 1, sell at 6)
