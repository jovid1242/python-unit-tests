import unittest
from datetime import datetime, timedelta, date
from calendar import Calendar

class TestCalendar(unittest.TestCase):
    def setUp(self):
        self.cal = Calendar()
        self.now = datetime.now()
        self.tomorrow = self.now + timedelta(days=1)
    
    def test_add_event(self):
        start = self.tomorrow.replace(hour=10, minute=0)
        end = self.tomorrow.replace(hour=11, minute=0)
        
        event = self.cal.add_event("Встреча", start, end)
        self.assertEqual(event.title, "Встреча")
        self.assertEqual(event.start, start)
        self.assertEqual(event.end, end)
        self.assertFalse(event.notified)
        self.assertEqual(len(self.cal.get_all_events()), 1)
    
    def test_add_event_invalid_time(self):
        start = self.tomorrow.replace(hour=11, minute=0)
        end = self.tomorrow.replace(hour=10, minute=0)
        
        with self.assertRaises(ValueError):
            self.cal.add_event("Ошибка", start, end)
    
    def test_add_conflicting_event(self):
        start1 = self.tomorrow.replace(hour=10, minute=0)
        end1 = self.tomorrow.replace(hour=11, minute=0)
        self.cal.add_event("Событие 1", start1, end1)
        
        start2 = self.tomorrow.replace(hour=10, minute=30)
        end2 = self.tomorrow.replace(hour=11, minute=30)
        
        with self.assertRaises(ValueError):
            self.cal.add_event("Событие 2", start2, end2)
    
    def test_get_event(self):
        event = self.cal.add_event("Тест", self.now, self.now + timedelta(hours=1))
        found = self.cal.get_event(event.id)
        self.assertEqual(found.id, event.id)
    
    def test_update_event(self):
        event = self.cal.add_event("Старое", self.now, self.now + timedelta(hours=1))
        
        new_start = self.now + timedelta(hours=2)
        new_end = self.now + timedelta(hours=3)
        
        self.cal.update_event(event.id, title="Новое", start=new_start, end=new_end)
        
        self.assertEqual(event.title, "Новое")
        self.assertEqual(event.start, new_start)
        self.assertEqual(event.end, new_end)
    
    def test_delete_event(self):
        event = self.cal.add_event("Удалить", self.now, self.now + timedelta(hours=1))
        self.assertEqual(len(self.cal.get_all_events()), 1)
        
        self.cal.delete_event(event.id)
        self.assertEqual(len(self.cal.get_all_events()), 0)
    
    def test_get_upcoming_events(self):
        soon = self.now + timedelta(minutes=30)
        event1 = self.cal.add_event("Скоро", soon, soon + timedelta(hours=1))
        
        later = self.now + timedelta(hours=2)
        event2 = self.cal.add_event("Потом", later, later + timedelta(hours=1))
        
        upcoming = self.cal.get_upcoming_events(60) 
        self.assertEqual(len(upcoming), 1)
        self.assertEqual(upcoming[0].id, event1.id)
    
    def test_mark_notified(self):
        event = self.cal.add_event("Тест", self.now, self.now + timedelta(hours=1))
        self.assertFalse(event.notified)
        
        self.cal.mark_notified(event.id)
        self.assertTrue(event.notified)
    
    def test_get_events_by_date(self):
        today_start = self.now.replace(hour=10, minute=0)
        today_end = today_start + timedelta(hours=1)
        self.cal.add_event("Сегодня", today_start, today_end)
        
        tomorrow_start = self.tomorrow.replace(hour=10, minute=0)
        tomorrow_end = tomorrow_start + timedelta(hours=1)
        self.cal.add_event("Завтра", tomorrow_start, tomorrow_end)
        
        today_events = self.cal.get_events_by_date(self.now.date())
        self.assertEqual(len(today_events), 1)
        self.assertEqual(today_events[0].title, "Сегодня")
    
    def test_check_conflicts(self):
        start = self.tomorrow.replace(hour=10, minute=0)
        end = self.tomorrow.replace(hour=11, minute=0)
        event = self.cal.add_event("Тест", start, end)
        
        conflict = self.cal.check_conflicts(start, end, exclude_id=event.id)
        self.assertFalse(conflict)
        
        conflict = self.cal.check_conflicts(
            self.tomorrow.replace(hour=10, minute=30),
            self.tomorrow.replace(hour=11, minute=30)
        )
        self.assertTrue(conflict)

if __name__ == '__main__':
    unittest.main()