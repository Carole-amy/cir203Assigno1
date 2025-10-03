import numpy as numpy
transaction_volumes = np.([
    [1000, 1200, 1100, 1300, 1050, 1250],
    [900, 1000, 950,1100,920,980],
    [800, 850, 820, 880, 810, 860],
    [700, 750, 720, 780, 710, 760],
])
print("Transaction Volumes:")
print(transaction_volumes)

total_transaction_per_branch = np.sum(transaction_volumes, axis=1)
print("\nTotal Transactions per Bracnch:")
print(total_transaction_per_branch)

branch_with_the_highest_transaction = np.argmax(total_transaction_per_branch) + 1
print(f"\nBranch with the highest total transactions: Branch {branch_with_the_highest_transaction}")

avarage_monthly_transaction_volume = np.mean(transaction_volumes)
print(f"\nAverage Monthly Transaction Volume: {average_monthly_transaction_volume:.2f}")

reshaped_transaction_volumes = transaction_volumes.reshaped(3, 8)
print("\nReshaped Transaction Volume:")
print(reshaped_transaction_volumes)
except ValueError:
    print("\nError: can't reshape the array to 3x8 without modifying the data")

