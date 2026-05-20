def food_delivery_report(orders):
    food = {}

    for student,restaurants,amount in orders:

        if student not in food:
            food[student]= {
                'total_spent':0,
                'restaurants':[],
                'orders':0
            }

        food[student]['restaurants'].append(restaurants)
        food[student]['total_spent'] +=amount
        food[student]['orders'] +=1
        
    return food

records = [
    ['James','pizza hut',130],
    ['Riya','subway',120],
    ['Kabir', 'popeyes',100],
    ['layla','al baik',200]
]

result = food_delivery_report(records)
print(result)
