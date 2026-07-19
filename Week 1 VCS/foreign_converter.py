print("--- Foreign Remittance Converter ---")
money_usd = float(input("Enter the USD amount sent: "))
exchange_rate = float(input("Enter the current exchange rate: "))
fee_percentage = float(input("Enter the service fee percentage: "))
gross_npr = money_usd * exchange_rate
fee_charged = gross_npr * (fee_percentage / 100)
final_amount_received = gross_npr - fee_charged
print("\n--- Remittance Breakdown ---")
print(f"Total Converted Amount: {gross_npr:.2f} NPR")
print(f"Bank/Agent Fee Charged ({fee_percentage}%): {fee_charged:.2f} NPR")
print(f"Final Amount Received by Family: {final_amount_received:.2f} NPR")
print("-------------------------------")