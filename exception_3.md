**תרגיל 1**

1. מזהה הסטודנט שרוצים לקבל. = Path Parameter
2. סינון סטודנטים לפי עיר. = Query Parameter
3. השם והגיל של סטודנט חדש. = Body
4. כמה תוצאות להחזיר בעמוד. = Path Parameter
5. הנתונים המעודכנים של סטודנט קיים. = Body



**תרגיל 2**

https://api.kodkod.dev/students/7/grades?semester=2&limit=5
/7/grades = מזהה סטודנט
?semester=2&limit=5 = Query Parameter



**תרגיל 3**

1. = https://api.x.com/students?city=haifa
2. = https://api.x.com/students?city=haifa&limit=10
3. = https://api.x.com/students/7
4. = https://api.x.com/students/7?grades=semester=1



**תרגיל 4**

PUT /students/7?notify=true
Content-Type: application/json
 
{"name": "Dana Cohen", "age": 25}

Path Parameter = /students/7 = לאיזה סטודנט ספציפי לגשת
Query Parameter = ?notify=true = רק עם notify=true רק אז לעדכן
body = {"name": "Dana Cohen", "age": 25} = מה אנחנו רוצים לעדכן באותו אחד 
Content-Type: application/json = הסבר על איזה סוג תוכן אנחנו מעבירים במקרה הזה json




**תרגיל 5**

1. GET /students?id=7 = students/7
2. GET /students/city/Haifa = /students?city=Haifa
3. GET /login?user=dana&password=1234 = login?user=dana , password שמים בבאדי 
4. GET /search?q=rock & roll = GET /search?q=rock%20%26%20roll


