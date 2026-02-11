import pandas as pd
import json
import datetime as datetime

# good for understanding

# for each data point i want
# the message date
# maybe id so i can fact check
# and then the amount of replies for each
count = []

# for the number of words
word_amt = []

# for each data point i want
# the message date
# maybe id so i can fact check
# and then the amount of time between each
time = []

# maybe a raw scatterplot for each text
# my points in one color
#  & his in another

mine = []
his = []

with open('messages_decoded.json') as json_data:
    data = json.load(json_data)
    df = pd.DataFrame(data['data'])
    last_sender = 0
    last_time = 0
    
    count_num = 0
    date_string = '2001-01-01'
    mod_date = datetime.datetime.strptime(date_string, '%Y-%m-%d')
    unix_timestamp = int(mod_date.timestamp())*1000000000

    # counts just in general the message flow over the course of time
    for r in df.itertuples(index=False):
        # check distance of first and last message
        if r[4] == last_sender:
            count_num += 1
        if r[4] != last_sender:
            date = int(r[7])

            new_date = int((r[7]+unix_timestamp)/1000000000)

            dt_object = datetime.datetime.utcfromtimestamp(new_date)
            formatted_time = dt_object.strftime('%Y-%m-%d')

            difference =  new_date - last_time

            # calculate first from last message
            point = {
                'difference': difference, 
                'from': last_sender,
                'day': formatted_time, 
                'date': r[7],
                'date_human': r[8].split(' ')[0]
            }
            time.append(point)

             # this is for calculating how many messages back and forth in the beginning
             # maybe we can also calculate word count
            p = {
                'count': count_num, 
                'from': last_sender,
                'date': r[7],
                'date_human': r[8]
            }
            count.append(p)
            count_num = 1

            # reset to the new section
            last_sender = r[4]
            last_time = new_date

        # # this is for calculating how many messages back and forth in the beginning
        # # maybe we can also calculate word count
        # if r[4] == last_sender:
        #     print('what num', count_num)
        #     count_num += 1
        # else:
        #     print('in here???')
        #     point = {
        #         'count': count_num, 
        #         'from': last_sender,
        #         'date': r[7],
        #         'date_human': r[8]
        #     }
        #     count.append(point)
        #     count_num = 0

        # this counts the amount of words / characters per message
        word_amt.append(
            {
                'amount': len(r[1]),
                'from': last_sender,
                'date': r[7],
                'date_human': r[8]
            }
        )

        # this gathers the individual data points sent back and forth for mapping
        point_text = {
            'date': r[7],
            'date_unix': r[8],
            'attributedBody': r[1]
        }
        if r[4] == 0:
            his.append(point_text)
        else:
            mine.append(point_text)




# for each reply from him
# i want to calculate the time difference between my replies
# also the number of replies i did send 

# issue where if multiple messages back to back from him,,, 
# need to like, iterate over each

# with open("data/word_count.json", "w") as f:
#     json.dump(word_amt, f)


with open("data/time_between_texts.json", "w") as f:
    json.dump(time, f)

# with open("data/num_of_replies.json", "w") as f:
#     json.dump(count, f)


# with open("data/my_text_dates.json", "w") as f:
#     json.dump(mine, f)


# with open("data/his_text_dates.json", "w") as f:
#     json.dump(his, f)