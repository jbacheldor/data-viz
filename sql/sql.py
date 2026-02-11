
import sqlite3
import pandas as pd

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option("display.expand_frame_repr", True)
pd.set_option('display.width', 1000)

pd.set_option('display.max_colwidth', None)

import re

def decode_message(row):
  msg_attributed_body = row['attributedBody']

  # Logic from https://github.com/my-other-github-account/imessage_tools
  body=''
  if msg_attributed_body is None:
    body = ''
  else:
    try:
      msg_attributed_body = msg_attributed_body.decode('utf-8', errors='replace')
    except AttributeError as err:
      pass

    if "NSNumber" in str(msg_attributed_body):
      msg_attributed_body = str(msg_attributed_body).split("NSNumber")[0]
      if "NSString" in msg_attributed_body:
        msg_attributed_body = str(msg_attributed_body).split("NSString")[1]
        if "NSDictionary" in msg_attributed_body:
          msg_attributed_body = str(msg_attributed_body).split("NSDictionary")[0]
          msg_attributed_body = msg_attributed_body[6:-12]
          body = msg_attributed_body
          if "�" in msg_attributed_body: 
            msg_attributed_body = msg_attributed_body.replace('�', '')
            body = msg_attributed_body
    
    if "\u2019" in str(body): 
      body = body.replace('\u2019', '\'')
    if "\u201c" in str(body): 
      body = body.replace("\u201c" , '\"')
    if "\u201d" in str(body):
      body = body.replace("\u201d" , '\"')
    if "\u0000" in str(body):
      body = body.replace("\u0000", '')
    # if "\ud83d" in str(body):
    # #   pin point emoji
    #   body = body.replace("\ud83d" , '\"')
    # if "\ude02" in str(body):
    # #   this is crying laughing emoji
    #   body = body.replace("\ude02" , '\"')



  body = re.sub(r'\n', ' ', body)
  return body


# Connect to SQLite database
conn = sqlite3.connect("/Users/jess/Library/Messages/chat.db")
cursor = conn.cursor() 
# chat_messages_df = pd.read_sql_query("SELECT ROWID, guid, attributedBody, date, date_read, date_delivered, is_from_me, is_read, handle_id FROM message WHERE handle_id IN (SELECT ROWID FROM handle WHERE uncanonicalized_id=3137018635) ORDER BY date;", conn)
chat_messages_df = pd.read_sql_query("SELECT  guid, attributedBody, date_read, date_delivered, is_from_me, is_read, handle_id , date, datetime(date / 1000000000,'unixepoch','31 years'), text FROM message T1 INNER JOIN chat_message_join T2 ON T2.chat_id IN (653, 696) AND T1.ROWID=T2.message_id ORDER BY T1.date;", conn)

# print(chat_messages_df.apply(decode_message, axis=1))
chat_messages_df['attributedBody'] = chat_messages_df.apply(decode_message, axis=1)

# print(chat_messages_df[36:38]['attributedBody'])


chat_messages_df.to_json('messages_decoded.json',orient='split')
# chat_messages_df.to_csv("your_name.csv")
