from datetime import datetime, timedelta

class Event:
    def __init__(self, title, start_time, end_time):
        if start_time >= end_time:
            raise ValueError("Время начала должно быть раньше конца")
        
        self.id = id(self)
        self.title = title
        self.start = start_time
        self.end = end_time
        self.notified = False
    
    def is_upcoming(self):
        return datetime.now() < self.start
    
    def is_ongoing(self):
        now = datetime.now()
        return self.start <= now <= self.end

class Calendar:
    def __init__(self):
        self.events = {}
    
    def add_event(self, title, start, end):
        for event in self.events.values():
            if (start < event.end and end > event.start):
                raise ValueError("Событие пересекается с другим")
        
        event = Event(title, start, end)
        self.events[event.id] = event
        return event
    
    def get_event(self, event_id):
        return self.events.get(event_id)
    
    def get_all_events(self):
        return list(self.events.values())
    
    def update_event(self, event_id, title=None, start=None, end=None):
        event = self.get_event(event_id)
        if not event:
            return False
        
        if title:
            event.title = title
        if start and end:
            if start >= end:
                raise ValueError("Время начала должно быть раньше конца")
            event.start = start
            event.end = end
        
        return True
    
    def delete_event(self, event_id):
        return bool(self.events.pop(event_id, None))
    
    def get_upcoming_events(self, minutes=60):
        now = datetime.now()
        deadline = now + timedelta(minutes=minutes)
        
        upcoming = []
        for event in self.events.values():
            if now < event.start <= deadline and not event.notified:
                upcoming.append(event)
        
        return upcoming
    
    def mark_notified(self, event_id):
        event = self.get_event(event_id)
        if event:
            event.notified = True
            return True
        return False
    
    def get_events_by_date(self, date):
        result = []
        for event in self.events.values():
            if event.start.date() == date:
                result.append(event)
        return result
    
    def check_conflicts(self, start, end, exclude_id=None):
        for event in self.events.values():
            if exclude_id and event.id == exclude_id:
                continue
            if (start < event.end and end > event.start):
                return True
        return False