def recharge(phone_number,amount):
    # this function is used to recharge a phone number with a specified amount
    if amount <= 0:
        print("Invalid amount. Please enter a positive value.")
        return
    # select the recharge method
    print("Select recharge method:")            
    recharge_method = input("Enter '1' for online recharge or '2' for offline recharge: ")
    if recharge_method == '1':
        print(f"Recharging {phone_number} with {amount} using online method.")
        # code to perform online recharge   
        