from project import calculate_damage, calculate_heal_amount, is_game_over


def test_calculate_damage():
    """Test damage calculation with random variance."""
    # Test with base strength
    damage = calculate_damage(10)
    assert isinstance(damage, int)
    # Damage should be base ± 5
    assert 5 <= damage <= 15
    
    # Test with zero strength (should still be non-negative)
    damage = calculate_damage(0)
    assert damage >= 0
    
    # Test multiple calls show variance
    results = {calculate_damage(10) for _ in range(50)}
    assert len(results) > 1, "Damage should vary due to randomness."
    
    # Test with high strength
    damage = calculate_damage(100)
    assert 95 <= damage <= 105


def test_calculate_heal_amount():
    """Test healing calculation respecting max HP"""
    # Test normal healing (not at max HP)
    heal = calculate_heal_amount(50, 100, 15)
    assert heal == 15, "Should heal full item effect when not near max."
    
    # Test healing when close to max HP
    heal = calculate_heal_amount(95, 100, 15)
    assert heal == 5, "Should only heal to max HP."
    
    # Test healing when at max HP
    heal = calculate_heal_amount(100, 100, 15)
    assert heal == 0, "Should heal 0 when already at max."
    
    # Test healing when at 1 HP
    heal = calculate_heal_amount(1, 100, 15)
    assert heal == 15, "Should heal full amount when low."
    
    # Edge case: healing equals missing HP
    heal = calculate_heal_amount(85, 100, 15)
    assert heal == 15


def test_is_game_over():
    """Test game over condition logic."""
    # Both alive - game continues
    assert is_game_over(True, True) == 0
    
    # Player dead - player loses
    assert is_game_over(False, True) == -1
    
    # Enemy dead - player wins
    assert is_game_over(True, False) == 1
    
    # Both dead - player loses (player death checked first)
    assert is_game_over(False, False) == -1
    
    # Test type is integer
    result = is_game_over(True, True)
    assert isinstance(result, int)
