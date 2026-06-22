import random
from models import UrlMapping


class UrlServices:

	def __init__(self, repo):
		self.repo = repo
		self.chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

	def generateCode(self):
		s = ""

		for _ in range(6):
			s += random.choice(self.chars)

		return s

	def createShortURL(self, long_url):

		# if long url already exists in the db -- do not generate the code 
		'''
		suppose if the url is like www.claveprep.com/longstring/longtsring/longstring
		we need to ensure like the www.claveprep.com is case insensitive	
		'''
		long_url=long_url.strip()
		parts=long_url.split('/',1)
		parts[0]=parts[0].lower()
		long_url='/'.join(parts)

		if self.repo.UrlExists(long_url) is None:

			code = self.generateCode()

			while self.repo.codeExists(code):
				code = self.generateCode()

			url_mapping = UrlMapping(code, long_url)

			self.repo.saveURL(url_mapping)

			return code

	def getLongURL(self, short_code):
		return self.repo.getURL(short_code)
