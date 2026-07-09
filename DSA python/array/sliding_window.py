 #---->>>   group 2 total = group 1 total - choclate left + choclate enter
#->  group 2 = 12 - 2 + 1
#->  11



def best_choclates(prices, window_size):
    current_total = sum(prices[0:window_size])
    best_total = current_total
    
    print(f"Window 1: {prices[0:window_size]} = {current_total}")
    
    for i in range(window_size, len(prices)):
        left_choclate = prices[i - window_size]
        right_choclate = prices[i]
        
        current_total = current_total - left_choclate + right_choclate
        
        window = prices[i - window_size + 1 : i + 1]
        print(f"Window:{window} = {current_total}")
        
        if current_total > best_total:
            best_total = current_total
            
    return best_total

prices = [2,5,3,4,9,6,7,6,2,5,6,8,2,4,9]
answer = best_choclates(prices ,3)
print("Best total", answer)




#--> Example 2 ...


arr = [2, 4, 6, 8, 10, 12]
k = 3

# First window
window_sum = sum(arr[:k])
print("Window Sum:", window_sum)

# Slide the window
for i in range(k, len(arr)):
    window_sum = window_sum - arr[i-k] + arr[i]
    print("Window Sum:", window_sum)