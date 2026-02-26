from datetime import datetime, timedelta

class Poll:
    def __init__(self, question, options, multiple=False):
        if len(options) < 2:
            raise ValueError("Нужно минимум 2 варианта")
        
        self.id = id(self)
        self.question = question
        self.options = {opt: 0 for opt in options}  
        self.multiple = multiple
        self.active = True
        self.created_at = datetime.now()
        self.voters = set() 
    
    def vote(self, user_id, option):
        if not self.active:
            return False, "Опрос закрыт"
        
        if option not in self.options:
            return False, "Нет такого варианта"
        
        if not self.multiple and user_id in self.voters:
            return False, "Вы уже голосовали"
        
        self.options[option] += 1
        self.voters.add(user_id)
        return True, "Голос учтен"
    
    def get_results(self):
        total = sum(self.options.values())
        results = {}
        
        for opt, votes in self.options.items():
            percent = (votes / total * 100) if total > 0 else 0
            results[opt] = {
                'votes': votes,
                'percent': round(percent, 1)
            }
        
        return results
    
    def close(self):
        self.active = False
    
    def total_votes(self):
        return sum(self.options.values())

class VotingSystem:
    def __init__(self):
        self.polls = {}
        self.users = set() 
    
    def create_poll(self, question, options, multiple=False):
        poll = Poll(question, options, multiple)
        self.polls[poll.id] = poll
        return poll
    
    def get_poll(self, poll_id):
        return self.polls.get(poll_id)
    
    def get_active_polls(self):
        return [p for p in self.polls.values() if p.active]
    
    def vote(self, poll_id, user_id, option):
        poll = self.get_poll(poll_id)
        if not poll:
            return False, "Опрос не найден"
        
        return poll.vote(user_id, option)
    
    def close_poll(self, poll_id):
        poll = self.get_poll(poll_id)
        if poll:
            poll.close()
            return True
        return False
    
    def delete_poll(self, poll_id):
        return bool(self.polls.pop(poll_id, None))
    
    def add_user(self, user_id):
        self.users.add(user_id)
    
    def get_poll_results(self, poll_id):
        poll = self.get_poll(poll_id)
        return poll.get_results() if poll else None