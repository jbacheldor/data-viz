
# love https://github.com/my-other-github-account/imessage_tools/tree/master
import datetime

# 01/01/2001

og_time = 584_991_698_695_372_288 


date_string = '2001-01-01'
mod_date = datetime.datetime.strptime(date_string, '%Y-%m-%d')
unix_timestamp = int(mod_date.timestamp())*1000000000
new_date = int((og_time+unix_timestamp)/1000000000)
date = datetime.datetime.fromtimestamp(new_date).strftime("%Y-%m-%d %H:%M:%S")

print(date)

# value = time.gmtime(td)
# print(value)
