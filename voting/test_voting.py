import unittest
from voting import VotingSystem

class TestVoting(unittest.TestCase):
    def setUp(self):
        self.vote = VotingSystem()
        self.poll = self.vote.create_poll(
            "Любимый язык программирования?",
            ["Python", "Java", "JavaScript"]
        )
        self.user1 = "user1"
        self.user2 = "user2"
    
    def test_create_poll(self):
        self.assertEqual(self.poll.question, "Любимый язык программирования?")
        self.assertEqual(len(self.poll.options), 3)
        self.assertTrue(self.poll.active)
        self.assertEqual(self.poll.total_votes(), 0)
    
    def test_create_poll_invalid(self):
        with self.assertRaises(ValueError):
            self.vote.create_poll("Плохой опрос", ["Только один"])
    
    def test_vote(self):
        success, msg = self.vote.vote(self.poll.id, self.user1, "Python")
        self.assertTrue(success)
        self.assertEqual(self.poll.options["Python"], 1)
        self.assertEqual(self.poll.total_votes(), 1)
    
    def test_vote_invalid_option(self):
        success, msg = self.vote.vote(self.poll.id, self.user1, "C++")
        self.assertFalse(success)
        self.assertEqual(msg, "Нет такого варианта")
    
    def test_vote_twice_single_choice(self):
        self.vote.vote(self.poll.id, self.user1, "Python")
        success, msg = self.vote.vote(self.poll.id, self.user1, "Java")
        self.assertFalse(success)
        self.assertEqual(msg, "Вы уже голосовали")
    
    def test_multiple_choice_poll(self):
        poll = self.vote.create_poll(
            "Что любите?",
            ["Кофе", "Чай", "Сок"],
            multiple=True
        )
        
        self.vote.vote(poll.id, self.user1, "Кофе")
        self.vote.vote(poll.id, self.user1, "Чай")
        
        self.assertEqual(poll.options["Кофе"], 1)
        self.assertEqual(poll.options["Чай"], 1)
        self.assertEqual(poll.total_votes(), 2)
    
    def test_get_results(self):
        self.vote.vote(self.poll.id, self.user1, "Python")
        self.vote.vote(self.poll.id, self.user2, "Python")
        
        results = self.poll.get_results()
        self.assertEqual(results["Python"]["votes"], 2)
        self.assertEqual(results["Python"]["percent"], 100.0)
        self.assertEqual(results["Java"]["votes"], 0)
        self.assertEqual(results["Java"]["percent"], 0.0)
    
    def test_close_poll(self):
        self.assertTrue(self.poll.active)
        self.vote.close_poll(self.poll.id)
        self.assertFalse(self.poll.active)
        
        success, msg = self.vote.vote(self.poll.id, self.user1, "Python")
        self.assertFalse(success)
        self.assertEqual(msg, "Опрос закрыт")
    
    def test_delete_poll(self):
        self.assertEqual(len(self.vote.polls), 1)
        self.vote.delete_poll(self.poll.id)
        self.assertEqual(len(self.vote.polls), 0)
    
    def test_get_active_polls(self):
        poll2 = self.vote.create_poll("Опрос 2", ["Да", "Нет"])
        self.vote.close_poll(self.poll.id)
        
        active = self.vote.get_active_polls()
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].id, poll2.id)

if __name__ == '__main__':
    unittest.main()