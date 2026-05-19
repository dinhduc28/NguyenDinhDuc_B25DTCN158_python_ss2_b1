

heart_rate=int(input('nhập nhịp tim :'))

if heart_rate>120:
    print('đỏ nguy kịch')
elif heart_rate>100:
    print('vàng bất thường')
elif heart_rate<60:
    print('xanh dương nhịp tim chậm ')
else:
    print('xanh lá ổn định ')
    
