import lab2.bmi as bmi

def test_bmi_normal_weight():
    result = bmi.calculate_bmi(1.73, 57)
    assert result == 0

def test_bmi_over_weight():
    result = bmi.calculate_bmi(1.73, 80)
    assert result == 1

def test_bmi_under_weight():
    #arrange - set up test data
    height = 1.73
    weight = 50
    #Act
    result = bmi.calculate_bmi(height, weight)
    assert result == -1
