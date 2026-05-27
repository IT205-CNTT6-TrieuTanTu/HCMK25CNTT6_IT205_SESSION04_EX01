total_invoice : int = int(input("Hãy nhập tổng số tiền hóa đơn ban đầu: "))
if total_invoice >= 500000 :
    total_invoice = total_invoice * 0.9
    discount_price = total_invoice * 0.1
    print(f"Số tiền đc giảm giá là {discount_price} ")
    print(f"Số tiền khác phải trả là {total_invoice} ")

else :
    print(f"Số tiền khác phải trả là {total_invoice} ")
5