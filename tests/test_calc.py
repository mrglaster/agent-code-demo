import pytest
from decimal import Decimal
import calc


class TestAdd:
    """Test cases for the add function."""
    
    def test_add_basic_integers(self):
        """Test basic addition with integers."""
        assert calc.add(2, 3) == 5
        assert calc.add(-1, 5) == 4
        assert calc.add(0, 0) == 0
    
    def test_add_basic_floats(self):
        """Test basic addition with floats."""
        assert calc.add(2.5, 3.7) == 6.2
        assert calc.add(-1.5, 2.5) == 1.0
        assert calc.add(0.0, 0.0) == 0.0
    
    def test_add_mixed_types(self):
        """Test addition with mixed numeric types."""
        assert calc.add(2, 3.5) == 5.5
        assert calc.add(4, 2.0) == 6.0
        assert calc.add(Decimal('2.5'), 3) == Decimal('5.5')
        assert calc.add(Decimal('1.5'), Decimal('2.5')) == Decimal('4.0')
    
    def test_add_large_numbers(self):
        """Test addition with large numbers."""
        assert calc.add(1000000, 2000000) == 3000000
        assert calc.add(-999999, 999999) == 0
        assert calc.add(1e10, 1e10) == 2e10
    
    def test_add_edge_cases(self):
        """Test addition edge cases."""
        assert calc.add(float('inf'), 1) == float('inf')
        assert calc.add(float('-inf'), 1) == float('-inf')
        # Note: inf + (-inf) results in NaN, which is not equal to anything
        result = calc.add(float('inf'), float('-inf'))
        assert str(result) == 'nan' or (result != result)  # NaN is not equal to itself
    
    def test_add_with_zero(self):
        """Test addition with zero."""
        assert calc.add(5, 0) == 5
        assert calc.add(0, 5) == 5
        assert calc.add(-3, 0) == -3
        assert calc.add(0, -3) == -3


class TestSub:
    """Test cases for the sub function."""
    
    def test_sub_basic_integers(self):
        """Test basic subtraction with integers."""
        assert calc.sub(5, 3) == 2
        assert calc.sub(3, 5) == -2
        assert calc.sub(0, 0) == 0
    
    def test_sub_basic_floats(self):
        """Test basic subtraction with floats."""
        assert calc.sub(5.5, 2.3) == 3.2
        assert calc.sub(2.5, 3.7) == pytest.approx(-1.2)  # Use pytest.approx for floating point
        assert calc.sub(0.0, 0.0) == 0.0
    
    def test_sub_mixed_types(self):
        """Test subtraction with mixed numeric types."""
        assert calc.sub(5, 2.5) == 2.5
        assert calc.sub(6.0, 3) == 3.0
        assert calc.sub(Decimal('5.5'), 2) == Decimal('3.5')
        assert calc.sub(Decimal('4.0'), Decimal('1.5')) == Decimal('2.5')
    
    def test_sub_large_numbers(self):
        """Test subtraction with large numbers."""
        assert calc.sub(3000000, 1000000) == 2000000
        assert calc.sub(0, 999999) == -999999
        assert calc.sub(1e10, 1e10) == 0
    
    def test_sub_edge_cases(self):
        """Test subtraction edge cases."""
        assert calc.sub(float('inf'), 1) == float('inf')
        assert calc.sub(float('-inf'), 1) == float('-inf')
        assert calc.sub(1, float('inf')) == float('-inf')
        assert calc.sub(1, float('-inf')) == float('inf')
    
    def test_sub_with_zero(self):
        """Test subtraction with zero."""
        assert calc.sub(5, 0) == 5
        assert calc.sub(0, 5) == -5
        assert calc.sub(-3, 0) == -3
        assert calc.sub(0, -3) == 3


class TestIsEven:
    """Test cases for the is_even function."""
    
    def test_is_even_positive_integers(self):
        """Test is_even with positive integers."""
        assert calc.is_even(2) == True
        assert calc.is_even(4) == True
        assert calc.is_even(6) == True
        assert calc.is_even(8) == True
    
    def test_is_even_negative_integers(self):
        """Test is_even with negative integers."""
        assert calc.is_even(-2) == True
        assert calc.is_even(-4) == True
        assert calc.is_even(-6) == True
        assert calc.is_even(-8) == True
    
    def test_is_even_odd_numbers(self):
        """Test is_even with odd numbers."""
        assert calc.is_even(1) == False
        assert calc.is_even(3) == False
        assert calc.is_even(5) == False
        assert calc.is_even(-1) == False
        assert calc.is_even(-3) == False
        assert calc.is_even(-5) == False
    
    def test_is_even_zero(self):
        """Test is_even with zero."""
        assert calc.is_even(0) == True
    
    def test_is_even_floats(self):
        """Test is_even with floats."""
        assert calc.is_even(2.0) == True
        assert calc.is_even(4.0) == True
        assert calc.is_even(1.0) == False
        assert calc.is_even(3.0) == False
        assert calc.is_even(-2.0) == True
        assert calc.is_even(-1.0) == False
    
    def test_is_even_large_numbers(self):
        """Test is_even with large numbers."""
        assert calc.is_even(1000000) == True
        assert calc.is_even(1000001) == False
        assert calc.is_even(-1000000) == True
        assert calc.is_even(-1000001) == False
    
    def test_is_even_decimal_numbers(self):
        """Test is_even with Decimal numbers."""
        assert calc.is_even(Decimal('2')) == True
        assert calc.is_even(Decimal('4')) == True
        assert calc.is_even(Decimal('1')) == False
        assert calc.is_even(Decimal('3')) == False
        assert calc.is_even(Decimal('0')) == True
        assert calc.is_even(Decimal('-2')) == True
        assert calc.is_even(Decimal('-1')) == False


class TestCalcIntegration:
    """Integration tests for calc functions."""
    
    def test_add_sub_consistency(self):
        """Test that add and sub are consistent."""
        a, b = 10, 5
        assert calc.add(a, b) - calc.sub(a, b) == 2 * b
        assert calc.add(a, b) == calc.sub(a + b, 0)
        assert calc.sub(a, b) == calc.add(a, -b)
    
    def test_is_even_with_add_sub_results(self):
        """Test is_even with results from add and sub."""
        assert calc.is_even(calc.add(2, 2)) == True
        assert calc.is_even(calc.add(2, 3)) == False
        assert calc.is_even(calc.sub(5, 3)) == True
        assert calc.is_even(calc.sub(5, 2)) == False
        assert calc.is_even(calc.add(1, 1)) == True
        assert calc.is_even(calc.add(1, 2)) == False