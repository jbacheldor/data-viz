import json 
import matplotlib.pyplot as plt
import datetime as datetime
import math 
import numpy as np

his_x = []
his_y = []
mine_x = []
mine_y = []

labels = []

current_date_his = ''
current_date_mine = ''

list_his = []
list_mine = []

# go through and make a line graph with time between each
with open('data/time_between_texts.json') as json_data:
    data = json.load(json_data)

    for row in data:
        # create x ticks

        print(mine_x)
        print(his_x)
        print(list_his)
        print(list_mine)

        if current_date_his == '' and row['from'] == 0:
            current_date_his = row['day']
        if current_date_mine == '' and row['from'] == 1:
            current_date_mine = row['day']
        
        if row['day'] not in labels:
            labels.append(row['day'])
        
        if row['from'] == 0:
            if row['day'] == current_date_his:
                list_his.append(row['difference'])
            else:
                count = 0
                for i in list_his:
                    count += i
                
                if len(list_his) == 0:
                    print('wahhho')
                    
                his_x.append((count / len(list_his))/60)
                his_y.append(row['day'])

                list_his = []
                current_date_his = row['day']
        else:
            if row['day'] == current_date_mine:
                list_mine.append(row['difference'])
            else:
                count = 0
                for i in list_mine:
                    count += i
                
                mine_x.append((count / len(list_mine)) /60)
                mine_y.append(row['day'])

                list_mine = []   
                current_date_mine = row['day']
    
    # ok do we wanna average it by like month
    # or do we wanna do a situation where like,, idk
    # we do all of it? 
    # maybe do all of it just to see

# days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']


x = np.arange(len(labels))

print(mine_x)
print(mine_y)
print(his_x)
print(his_y)

plt.plot(mine_y, mine_x, label = "mine")
plt.plot(his_y, his_x, label = 'his')
plt.xticks(x, labels, rotation=45)
plt.ylim(top="4000", bottom="0")
plt.title('Time Between Texts')
plt.xlabel('Date')
plt.ylabel('Time !!!')

plt.show()