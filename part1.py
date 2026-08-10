raw_rooms = [ 
{"room_no": "R301", "type": "deluxe", "price": 1200000, "status": "available"}, 
{"room_no": " r101 ", "type": "standard", "price": 500000, "status": "available"}, 
{"room_no": "R202", "type": "suite", "price": 2500000, "status": "occupied"}, 
{"room_no": "R102", "type": "standard", "price": 600000, "status": "maintenance"}, 
{"room_no": "R302", "type": "deluxe", "price": 1500000, "status": "available"} 
] 

# 1.1
def clean_and_validate_rooms():
    for i in raw_rooms:
        i['room_no'] = i['room_no'].strip().upper()
        if not i['room_no'].startswith('R') or i['room_no'].startswith('r'):
            raw_rooms.remove(i)
    print(raw_rooms)

clean_and_validate_rooms()


# 1.2
def search_rooms(price, status):
    rooms = []
    for i in raw_rooms:
        if i['price'] <= price and i['status'] == status or i['status'] is None:
            rooms.append(i)
    if not rooms:
        print('Không có phòng')
    else:
        print(rooms)

search_rooms(50000, 'available')


# 1.3
def sort_rooms_by_price_desc():
    number = len(raw_rooms)
    for i in (number-1):
        for j in (number - 1 - i):
            if raw_rooms[i]['price'] < raw_rooms[j]['price']:
                temp = raw_rooms[i]['price']
                raw_rooms[i]['price'] = raw_rooms[j]['price']
                raw_rooms[j]['price'] = temp
    print(raw_rooms)

sort_rooms_by_price_desc()