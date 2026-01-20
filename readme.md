On getting iMessage data:
https://apple.stackexchange.com/questions/414042/download-entire-imessage-history-with-one-person-as-plain-text 

On getting access: 
https://spin.atomicobject.com/search-imessage-sql/ 


List of commands: 
sqlite3 ~/Library/Messages/chat.db 
SELECT * FROM handle;
<!-- if u know the exact number -->
SELECT * FROM handle WHERE uncanonicalized_id=3137018635;

To get general schema run
.schema message 

SELECT handle_id, date, datetime(date / 1000000000,'unixepoch','31 years'), text 
FROM message T1 
INNER JOIN chat_message_join T2 
    ON T2.chat_id=128
    AND T1.ROWID=T2.message_id 
ORDER BY T1.date;


---

<!-- this should give u row ids or what i think are handles -->
SELECT ROWID FROM handle WHERE uncanonicalized_id=3137018635

SELECT ROWID, guid, text, attributedBody, date, date_read, date_delivered, is_from_me, is_read, handle_id FROM message WHERE handle_id IN (SELECT ROWID FROM handle WHERE uncanonicalized_id=3137018635);

.mode json
.output output.json

----

//
oorrrr you can go and download this guy and view your sql gui style:
https://sqlitebrowser.org/dl/


//
issue where the text is showing up as null somehow??
but it is showing up in imessage so it's somewhere
https://www.reddit.com/r/osx/comments/uevy32/texts_are_missing_from_mac_chatdb_file_despite/

// blob data 
https://www.reddit.com/r/osx/comments/1jvgaa0/chatdb_messagetext_values_suddenly_mostly_null/
https://chrissardegna.com/blog/reverse-engineering-apples-typedstream-format/ 
https://stackoverflow.com/questions/75330393/how-can-i-read-the-attributedbody-column-in-macos-imessage-database 


light reading:
https://simon-aubury.medium.com/my-data-your-llm-paranoid-analysis-of-imessage-chats-with-openai-llamaindex-duckdb-60e5eb9e23e3 