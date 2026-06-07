from Locator_Simulator import simulate_movement
def test_MovementSimulation():
    prev = (48.2105, 16.3721)
    for i in range(5):
        result = simulate_movement()
        assert prev != result
        prev = result
#