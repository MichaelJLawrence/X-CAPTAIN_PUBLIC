#xcaptain_gateway_dispatch.py

import logging
###===============================================
# EVENT HANDLING FOR COMMUNICATIONS GATEWAY EVENTS
###===============================================

###!!!BACKLOG 005!!!###
###We need to wrap these in try/except frames.
###
class gateway_dispatch:
	def __init__(self):
		self.subscribers={}

	def subscribe(self,event,handler,priority=0):
		if event not in self.subscribers:
			self.subscribers[event]=[]
		self.subscribers[event].append((priority,handler))
		
		self.subscribers[event].sort(key=self.get_priority,reverse=True) 

	def on_event(self,event,*args):
		for priority,handler in self.subscribers[event]:
			handler(*args)
			
			
	def list_subscribers(self):
		for event,subscribers in self.subscribers.items():
			for subscriber in subscribers:
				print (f"{event}: {subscriber}")
				logging.debug (f"{event}: {subscriber}")
				
	def get_priority(self,item):
		return item[0]
