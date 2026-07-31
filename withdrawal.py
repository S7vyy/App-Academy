balance = 1000.50
withdrawal = float(input('Enter the money you wish to withdraw: '))

if withdrawal <= balance:
    balance -= withdrawal
else:
    print('Declined! Insufficient Funds.')

if withdrawal <= 0:
    print("Invaild amount! You must withdraw more than R 0.")

print(f'Money withdrawn: R {withdrawal: .2f} \nBank balance: R {balance: .2f}')
