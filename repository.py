# repository.py
from models import UrlMapping
class UrlRepo:
	def __init__(self,conn):
		self.conn=conn

	# Create for the the table to understand the indices

	def saveURL(self,url_mapping:UrlMapping):
		cur=self.conn.cursor()

		cur.execute(
		"""
		INSERT INTO urls(short_code,long_url)
		Values (%s,%s)
		""",
		(url_mapping.short_code,
			url_mapping.long_url)

		)
		self.conn.commit()




	def getURL(self,short_code):
		cur=self.conn.cursor()

		cur.execute("""

			SELECT long_url FROM urls WHERE short_code =%s
			""",
			(short_code,)
			)
		row=cur.fetchone()
		if row:
			return row[0]
		return None

		

	def codeExists(self,short_code):
		cur=self.conn.cursor()

		cur.execute("""
			SELECT 1 FROM urls WHERE short_code =%s
			""",
			(short_code,)

			)
		return cur.fetchone() is not None 


	def UrlExists(self,long_url):
		cur=self.conn.cursor()

		cur.execute("""
		SELECT short_code FROM urls WHERE LONG_URL=%s
		""",
		(long_url,)
		
		)
		row=cur.fetchone()
		if row:
			return row[0]
		return None


