import itertools
import random
import unittest

from crossword import model


class ModelTests(unittest.TestCase):
    def test_recent_rounds_outweigh_old_ones(self):
        from crossword import learner
        x = model.vector("sports_fan", False, False, False, 0.0, 1, 6, 2, 50)
        state = learner.initial_state()
        learner.refit(state, [{"x": x, "y": 1, "w": 1.0}] * 8, 1)
        learner.refit(state, [{"x": x, "y": 0, "w": 1.0}] * 8, 2)
        mean = [state["model"]["mean"][n] for n in model.NAMES]
        mixed, _ = model.fit([(x, 1, 1.0)] * 8 + [(x, 0, 1.0)] * 8)
        self.assertLess(model.predict(mean, x), model.predict(mixed, x))

    def test_guessability_is_on_a_log_odds_scale_and_only_for_outsiders(self):
        self.assertAlmostEqual(0.0, model.log_odds(50))
        self.assertGreater(model.log_odds(20) - model.log_odds(2), model.log_odds(60) - model.log_odds(42))
        i = model.NAMES.index("guessable")
        self.assertEqual(0.0, model.vector("sports_fan", True, False, False, 0.0, 1, 6, 2, guessable=2)[i])

    def test_recovers_known_weights_from_simulated_plays(self):
        rng = random.Random(1)
        truth = {"intercept": -0.5, "own_topic": 1.5, "headline_self": 1.0, "directness": 0.9,
                 "crossings": 0.4}
        true_w = [truth.get(n, 0.0) for n in model.NAMES]
        data = []
        for _ in range(4000):
            x = model.vector(rng.choice(("sports_fan", "entertainment_fan", "current_affairs_fan")),
                             rng.random() < .4, rng.random() < .3, rng.random() < .2, rng.random(),
                             rng.choice((1, 2, 3)), rng.randint(3, 9), rng.randint(1, 4), 50)
            data.append((x, int(rng.random() < model.predict(true_w, x)), 1.0))
        mean, cov = model.fit(data)
        sd = [cov[i][i] ** 0.5 for i in range(len(mean))]
        for name, value in truth.items():
            self.assertAlmostEqual(value, mean[model.NAMES.index(name)], delta=0.3, msg=name)
        self.assertLess(sd[model.NAMES.index("directness")], 0.1)

    def test_no_data_returns_prior(self):
        mean, cov = model.fit([])
        self.assertEqual([model.PRIOR[n][0] for n in model.NAMES], mean)
        for i, name in enumerate(model.NAMES):
            self.assertAlmostEqual(model.PRIOR[name][1] ** 2, cov[i][i])

    def test_more_variance_pulls_probability_towards_half(self):
        x = [1.0, 1.0]
        for mean in ([2.0, 0.5], [-2.0, -0.5]):
            plain = model.predict(mean, x)
            small = model.predict(mean, x, [[0.1, 0], [0, 0.1]])
            large = model.predict(mean, x, [[3.0, 0], [0, 3.0]])
            self.assertLess(abs(large - 0.5), abs(small - 0.5))
            self.assertLess(abs(small - 0.5), abs(plain - 0.5))
            self.assertEqual(plain > 0.5, large > 0.5)

    def test_poisson_binomial_matches_enumeration(self):
        probs = [.1, .5, .9, .3, .7, .2, .8, .6]
        brute = [0.0] * 9
        for outcome in itertools.product((0, 1), repeat=8):
            p = 1.0
            for hit, q in zip(outcome, probs):
                p *= q if hit else 1 - q
            brute[sum(outcome)] += p
        for a, b in zip(brute, model.poisson_binomial(probs)):
            self.assertAlmostEqual(a, b)
        self.assertAlmostEqual(brute[5] + brute[6], model.p_in_band(probs))


if __name__ == "__main__":
    unittest.main()
